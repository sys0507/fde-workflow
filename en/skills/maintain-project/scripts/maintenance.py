#!/usr/bin/env python3
"""Scoped file/evidence checks for maintain-project; never judges product semantics."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone


RUNTIME = '.fde/maintenance'
LEGACY_RUNTIME = '.codex/maintenance'  # projects initialized by earlier versions keep their runtime path


def runtime(root):
    if not (root / RUNTIME).exists() and (root / LEGACY_RUNTIME).exists():
        return LEGACY_RUNTIME
    return RUNTIME


def stamp():
    return datetime.now(timezone.utc).isoformat()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_path(root, value):
    if not isinstance(value, str) or not value or Path(value).is_absolute():
        raise ValueError('path must be a non-empty relative path inside the project')
    path = root / value
    if not path.resolve().is_relative_to(root) or path.resolve() == root:
        raise ValueError(f'path must not point outside the project or at its root: {value}')
    return path


def fingerprint(root, value, ancestors=()):
    path = safe_path(root, value)
    if not path.exists():
        return None
    if path.is_file():
        return digest(path.read_bytes())
    if not path.is_dir():
        raise ValueError(f'unsupported file type: {value}')
    resolved = path.resolve()
    if resolved in ancestors:
        raise ValueError(f'check input contains a cyclic directory link: {value}')
    files = {}
    for child in sorted(path.rglob('*')):
        name = child.relative_to(root).as_posix()
        safe_path(root, name)
        if child.is_file():
            files[name] = digest(child.read_bytes())
        elif child.is_dir():
            files[name + '/'] = fingerprint(root, name, ancestors + (resolved,)) if child.is_symlink() else 'directory'
    return digest(json.dumps(files, sort_keys=True).encode())


def valid_id(value):
    if not isinstance(value, str) or not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}', value):
        raise ValueError('change IDs and check names may only use letters, digits, underscores and hyphens, 80 characters at most')
    return value


def state_path(root, change_id):
    return safe_path(root, f'{runtime(root)}/runs/{valid_id(change_id)}.json')


def write_json(path, value, exclusive=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(value, ensure_ascii=False, indent=2) + '\n'
    if exclusive:
        with path.open('x', encoding='utf-8') as stream:
            stream.write(content)
        return
    fd, temporary = tempfile.mkstemp(prefix='.write-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            stream.write(content)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def read_state(root, change_id):
    result = json.loads(state_path(root, change_id).read_text(encoding='utf-8'))
    if result.get('schema_version') != 1 or result.get('project') != str(root):
        raise ValueError('run record version or project does not match')
    return result


def ensure_ignore(root):
    path = safe_path(root, '.gitignore')
    content = path.read_text(encoding='utf-8') if path.exists() else ''
    rule = f'/{runtime(root)}/'
    if rule not in content.splitlines():
        path.write_text(content + ('\n' if content and not content.endswith('\n') else '') + rule + '\n', encoding='utf-8')


CALLER_DIRECTIONS = ('references', 'targets')
RECENT_MINUTES = 15
LATE_BASELINE = ('These source files were modified within the last {minutes} minutes: {paths}. begin must run before the first edit; '
                 'if those edits belong to this change, the baseline is no longer the original state, a "no changes" result from check cannot be trusted, and the verification record must say so.')


def validate_callers(scope):
    """Shared callers must be declared up front: search commands for both directions, or an explicit reason."""
    callers = scope.get('callers')
    note = str(scope.get('callers_note', '')).strip()
    if not isinstance(callers, list):
        raise ValueError('declare the searches for shared callers: callers is an array whose items have direction (references or targets) and search (the actual command); '
                         'when there is truly no shared entry point, write "callers": [] and explain in callers_note')
    if not callers:
        if not note:
            raise ValueError('when callers is empty, callers_note must explain why this change has no shared callers')
        return []
    seen = set()
    for item in callers:
        if not isinstance(item, dict) or item.get('direction') not in CALLER_DIRECTIONS or not str(item.get('search', '')).strip():
            raise ValueError('each callers item needs direction (references or targets) and the actual search command')
        seen.add(item['direction'])
    if seen != set(CALLER_DIRECTIONS) and not note:
        raise ValueError('callers must cover both references (who uses the changed files) and targets (all entry points of what the change jumps to or calls); '
                         'with only one direction, explain in callers_note why the other does not apply')
    return [{'direction': item['direction'], 'search': item['search'].strip()} for item in callers]


def recently_modified(root, sources):
    """Sources edited just before begin. A project that was copied or checked out moments ago is not an edit."""
    now = time.time()
    declared = {safe_path(root, value).resolve() for value in sources}
    others = sorted(p.stat().st_mtime for p in walk_files(root, SKIP_DIRS - {'docs', 'tests', 'evals', 'Raw'}, 500)
                    if p.resolve() not in declared and p.name != '.gitignore')
    recent = [t for t in others if now - t <= RECENT_MINUTES * 60]
    fresh_copy = len(recent) >= 3 and len(recent) * 2 > len(others)
    threshold = recent[len(recent) // 2] + FRESH_COPY_SECONDS if fresh_copy else now - RECENT_MINUTES * 60
    found = []
    for value in sources:
        path = safe_path(root, value)
        if path.is_file() and threshold < path.stat().st_mtime <= now:
            found.append(value)
    return found


# --- business data: watched automatically, backed up on request ---------------------------------------------
DATA_DIRS = {'data', 'exports', 'exchange', 'outbox', 'uploads', 'db'}
DATA_SUFFIXES = {'.json', '.jsonl', '.csv', '.tsv', '.db', '.sqlite', '.sqlite3', '.xlsx', '.xls', '.parquet'}
SKIP_DIRS = {'.git', '.fde', '.codex', '.agents', '.claude', 'node_modules', '__pycache__', 'dist', 'build',
             'tests', 'test', 'fixtures', 'evals', 'docs', 'Raw', '.venv', 'venv'}
WATCH_LIMIT = 200
FRESH_COPY_SECONDS = 60


def walk_files(root, skip=SKIP_DIRS, limit=5000):
    count = 0
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in skip)
        for name in sorted(names):
            count += 1
            if count > limit:
                return
            yield Path(folder) / name


def data_snapshot(root, declared):
    """Content and write time of business data files, so a change (even one that was put back) is noticed."""
    found = {}
    boundaries = [safe_path(root, value).resolve() for value in declared]
    for path in walk_files(root):
        parts = path.relative_to(root).parts
        if path.suffix.lower() not in DATA_SUFFIXES or not DATA_DIRS & {p.lower() for p in parts[:-1]}:
            continue
        if any(path.resolve().is_relative_to(boundary) for boundary in boundaries):
            continue
        found['/'.join(parts)] = {'sha256': digest(path.read_bytes()), 'mtime_ns': path.stat().st_mtime_ns}
        if len(found) >= WATCH_LIMIT:
            break
    return found


def data_changes(root, state):
    """(files whose content differs now, files that were rewritten but hold the same content)."""
    changed, rewritten = [], []
    for value, before in state.get('watched_data', {}).items():
        path = safe_path(root, value)
        if not path.is_file() or digest(path.read_bytes()) != before['sha256']:
            changed.append(value)
        elif path.stat().st_mtime_ns != before['mtime_ns']:
            rewritten.append(value)
    return changed, rewritten


def backup(root, paths, label):
    """Copy files to the ignored runtime directory and return a restore command that can be run as is."""
    folder = safe_path(root, f'{Path(runtime(root)).parent.as_posix()}/backups/{valid_id(label)}')
    if folder.exists():
        raise ValueError('a backup with this name exists; use another --name, existing backups are never overwritten')
    files = []
    for value in paths:
        source = safe_path(root, value)
        if not source.exists():
            raise ValueError(f'path to back up does not exist: {value}')
        for path in ([source] if source.is_file() else sorted(p for p in source.rglob('*') if p.is_file())):
            files.append(path.relative_to(root).as_posix())
    if not files:
        raise ValueError('there are no files to back up')
    manifest = {'schema_version': 1, 'created_at': stamp(), 'files': {}}
    for value in dict.fromkeys(files):
        target = folder / 'files' / value
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / value, target)
        manifest['files'][value] = digest(target.read_bytes())
        if manifest['files'][value] != digest((root / value).read_bytes()):
            raise ValueError(f'backup content differs from the original: {value}')
    write_json(folder / 'manifest.json', manifest)
    ignore_backups(root)
    script = Path(__file__).resolve()
    return {'status': 'backed_up', 'name': label, 'location': folder.relative_to(root).as_posix(),
            'files': len(manifest['files']),
            'restore_command': f'python "{script}" restore --project "{root}" --name {label}',
            'manual_restore': f'copy the files under {folder.relative_to(root).as_posix()}/files/ back to the project root, keeping their relative paths'}


def ignore_backups(root):
    path = safe_path(root, '.gitignore')
    content = path.read_text(encoding='utf-8') if path.exists() else ''
    rule = f'/{Path(runtime(root)).parent.as_posix()}/backups/'
    if rule not in content.splitlines():
        path.write_text(content + ('\n' if content and not content.endswith('\n') else '') + rule + '\n', encoding='utf-8')


def restore(root, label):
    folder = safe_path(root, f'{Path(runtime(root)).parent.as_posix()}/backups/{valid_id(label)}')
    manifest = json.loads((folder / 'manifest.json').read_text(encoding='utf-8'))
    for value, expected in manifest['files'].items():
        source = folder / 'files' / value
        if not source.is_file() or digest(source.read_bytes()) != expected:
            raise ValueError(f'backup file missing or damaged, nothing was restored: {value}')
    for value in manifest['files']:
        target = safe_path(root, value)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(folder / 'files' / value, target)
    return {'status': 'restored', 'name': label, 'files': len(manifest['files'])}


# --- commands quoted in a verification record must have a receipt ---------------------------------------------
PENDING = '### To Fill In'
RUNNERS = {'python', 'py', 'python3', 'pytest', 'node', 'npm', 'npx', 'pnpm', 'yarn', 'java', 'mvn', 'gradle',
           'dotnet', 'go', 'cargo', 'curl'}
NOT_RUN_WORDS = ('not run', 'not been run', 'never ran', 'not executed', 'from reading the code', 'inferred', 'to run later', 're-check', 'suggested', 'blocked', 'to be run')


def command_tokens(text):
    """Comparable form of a command: same interpreter spelling, file names without their folders."""
    words = [w.strip('"\'') for w in text.split()]
    words = [w for w in words if w]
    if not words:
        return []
    words[0] = re.sub(r'\.exe$', '', re.split(r'[\\/]', words[0])[-1].lower())
    if words[0] in ('py', 'python3') or re.fullmatch(r'python\d[\d.]*', words[0]):
        words[0] = 'python'
        if len(words) > 1 and re.fullmatch(r'-\d(\.\d+)?', words[1]):
            del words[1]
    return [re.split(r'[\\/]', w)[-1] if re.search(r'[\\/]', w) and not w.startswith('-') else w for w in words]


def quoted_commands(text):
    """Runner commands in inline code or on prompt lines, unless the line says they were not run."""
    for line in text.split('\n'):
        if any(word in line.lower() for word in NOT_RUN_WORDS):
            continue
        candidates = re.findall(r'`([^`\n]+)`', line)
        prompt = re.match(r'\s*(?:\$|>|PS[^>]*>)\s+(.+)$', line)
        if prompt:
            candidates.append(prompt.group(1))
        for item in candidates:
            tokens = command_tokens(item)
            if len(tokens) > 1 and tokens[0] in RUNNERS:
                yield item.strip(), tokens


def has_receipt(tokens, receipts):
    prefix = []
    for token in tokens:
        if token in ('...', '…') or token.startswith('<'):
            break
        prefix.append(token)
    return any(prefix == run[i:i + len(prefix)] for run in receipts for i in range(len(run) - len(prefix) + 1))


def change_section(text, change_id):
    start = text.find(f'## Change {change_id}\n')
    if start < 0:
        return None
    end = text.find('\n## ', start + 1)
    return start, len(text) if end < 0 else end


def unreceipted_commands(root, state):
    value = state.get('record_path')
    if not value or not safe_path(root, value).is_file():
        return []
    text = safe_path(root, value).read_text(encoding='utf-8')
    section = change_section(text, state['id'])
    if not section:
        return []
    body = text[section[0]:section[1]]
    body = body[body.find(PENDING):] if PENDING in body else ''
    receipts = [command_tokens(' '.join(r['argv'])) for r in state['checks'].values() if r.get('execution') == 'ran']
    return list(dict.fromkeys(item for item, tokens in quoted_commands(body) if not has_receipt(tokens, receipts)))


# --- project conventions that must be decided, not forgotten ----------------------------------------------------
def undecided_evals(root, documents):
    """Existing eval folders for which the change neither updates nor keeps a suite."""
    declared = {value.replace('\\', '/') for value in documents}
    missing = []
    for folder in [root / 'evals', *sorted(p / 'evals' for p in root.iterdir() if p.is_dir() and p.name not in SKIP_DIRS)]:
        if folder.is_dir() and any(folder.glob('*.json')):
            name = folder.relative_to(root).as_posix()
            if not any(value.startswith(name + '/') for value in declared):
                missing.append(name)
    return missing


def unvalidated_completion(root, state):
    """tasks.md files this change marked completed without a passing --require-complete run."""
    found = []
    for doc in state['documents']:
        value = doc['path']
        path = safe_path(root, value)
        if path.name != 'tasks.md' or not path.is_file() or fingerprint(root, value) == state['before'][value]:
            continue
        if re.search(r'(?m)^status:\s*completed\s*$', path.read_text(encoding='utf-8')[:600]):
            found.append(value)
    validated = any(r.get('execution') == 'ran' and r.get('exit_code') == 0
                    and any('validate_feature_specs.py' in a for a in r['argv']) and '--require-complete' in r['argv']
                    for r in state['checks'].values())
    return [] if validated else found


def external_scripts(root, argv):
    """Existing files named in a check command that live outside the project or inside the runtime directory."""
    base, runtime_dir = root.resolve(), (root / runtime(root)).resolve()
    found = []
    for arg in argv[1:]:
        try:
            path = Path(arg)
            path = (path if path.is_absolute() else root / path).resolve()
            if not path.is_file():
                continue
        except (OSError, ValueError):
            continue
        if not path.is_relative_to(base) or path.is_relative_to(runtime_dir):
            found.append(arg)
    return found


def begin(root, scope, session_id):
    if not isinstance(scope, dict):
        raise ValueError('the change scope must be a JSON object')
    change_id = valid_id(scope.get('id'))
    if state_path(root, change_id).exists():
        raise ValueError('this change ID already exists; baselines and past results are never overwritten')
    if not isinstance(scope.get('request'), str) or not scope['request'].strip():
        raise ValueError('a description of the request is required')
    sources = scope.get('sources', [])
    documents = scope.get('documents', [])
    protected = scope.get('protected', [])
    checks = scope.get('checks', [])
    if not isinstance(sources, list) or not sources:
        raise ValueError('at least one source file of this change is required')
    if not isinstance(documents, list) or not isinstance(protected, list):
        raise ValueError('documents and protected must be arrays')
    if not isinstance(checks, list) or not checks or len(checks) != len(set(checks)):
        raise ValueError('a list of unique check names is required')
    for name in checks:
        valid_id(name)
    callers = validate_callers(scope)
    doc_paths = []
    for doc in documents:
        if not isinstance(doc, dict) or doc.get('action') not in ('update', 'keep') or not str(doc.get('reason', '')).strip():
            raise ValueError('each document needs path, an update/keep decision and a reason')
        doc_paths.append(doc['path'])
    paths = sources + doc_paths
    if len(paths) != len(set(paths)):
        raise ValueError('source and document paths must not repeat')
    for value in paths:
        path = safe_path(root, value)
        if path.exists() and not path.is_file():
            raise ValueError(f'list individual files as sources and documents: {value}')
        for boundary in protected:
            if path.resolve().is_relative_to(safe_path(root, boundary).resolve()):
                raise ValueError(f'the change scope overlaps a protected path: {value}')
    undecided = undecided_evals(root, doc_paths)
    if undecided:
        raise ValueError('the project already has acceptance cases (' + ', '.join(undecided) + '); documents must list at least one related suite '
                         'with update or keep and a reason. When observable behavior is added or changed it is usually update')
    if session_id:
        for path in safe_path(root, f'{runtime(root)}/runs').glob('*.json'):
            prior = json.loads(path.read_text(encoding='utf-8'))
            if prior.get('session_id') == session_id and prior.get('state') == 'open':
                raise ValueError('this session already has an active change; finish or pause it before starting a new scope')
    before = {value: fingerprint(root, value) for value in paths + protected}
    recent = recently_modified(root, sources)
    result = {'schema_version': 1, 'project': str(root), 'id': change_id,
              'request': scope['request'], 'session_id': session_id, 'state': 'open',
              'sources': sources, 'documents': documents, 'protected': protected,
              'required_checks': checks, 'callers': callers,
              'before': before, 'checks': {}, 'watched_data': data_snapshot(root, sources + doc_paths),
              'started_at': stamp()}
    if str(scope.get('callers_note', '')).strip():
        result['callers_note'] = scope['callers_note'].strip()
    if recent:
        result['late_baseline_suspects'] = recent
    ensure_ignore(root)
    write_json(state_path(root, change_id), result, exclusive=True)
    summary = {'status': 'begun', 'id': change_id, 'session_bound': bool(session_id),
               'record': f'{runtime(root)}/runs/{change_id}.json'}
    if recent:
        summary['warnings'] = [LATE_BASELINE.format(paths=', '.join(recent), minutes=RECENT_MINUTES)]
    return summary


def require_open(state):
    if state['state'] != 'open':
        raise ValueError('this change is not active')


def run_check(root, state, name, argv, inputs, timeout, extra=False):
    require_open(state)
    if name not in state['required_checks'] and not extra:
        raise ValueError('the check name is not in the scope of this change; add --extra for additional manual verification')
    if not argv:
        raise ValueError('the actual check command is missing')
    selected = list(dict.fromkeys(state['sources'] + inputs))
    before = {value: fingerprint(root, value) for value in selected}
    if any(before[value] is None for value in inputs):
        raise ValueError('a declared extra check input does not exist yet')
    output = safe_path(root, f'{runtime(root)}/logs/{state["id"]}-{valid_id(name)}.txt')
    output.parent.mkdir(parents=True, exist_ok=True)
    receipt = {'argv': argv, 'cwd': str(root), 'inputs': before, 'started_at': stamp(),
               'output_path': output.relative_to(root).as_posix()}
    try:
        result = subprocess.run(argv, cwd=root, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, timeout=timeout, check=False)
        receipt.update(exit_code=result.returncode, execution='ran')
        data = result.stdout
    except subprocess.TimeoutExpired as exc:
        receipt.update(exit_code=None, execution='error', error='check timed out')
        data = exc.stdout or b''
    except OSError as exc:
        receipt.update(exit_code=None, execution='error', error=str(exc))
        data = b''
    after = {value: fingerprint(root, value) for value in selected}
    receipt['inputs_unchanged_during_check'] = before == after
    receipt['finished_at'] = stamp()
    receipt['output_truncated'] = len(data) > 200_000
    output.write_bytes(data[:200_000])
    receipt['output_sha256'] = digest(output.read_bytes())
    external = external_scripts(root, argv)
    if external:
        receipt['external_scripts'] = external
    if extra and name not in state['required_checks']:
        receipt['extra'] = True
    state['checks'][name] = receipt
    write_json(state_path(root, state['id']), state)
    if receipt['execution'] == 'error':
        status = 'error'
    else:
        status = 'pass' if receipt['exit_code'] == 0 and before == after else 'fail'
    outcome = {'status': status, 'id': state['id'], 'check': name, 'receipt': receipt}
    if external:
        outcome['warnings'] = ['The check script is outside the project or inside the runtime directory, so others cannot re-run it: ' + ', '.join(external)
                               + '. Put scripts that serve as formal evidence into the project test folder (add a case to an existing test script when possible) and run again.']
    return outcome


def block_check(root, state, name, reason):
    """Record that a required check could not run for an environment reason (not a behavior failure)."""
    require_open(state)
    if name not in state['required_checks']:
        raise ValueError('the check name is not in the scope of this change')
    if not reason.strip():
        raise ValueError('a reason for being blocked is required')
    state['checks'][name] = {'execution': 'blocked', 'reason': reason.strip(), 'recorded_at': stamp()}
    write_json(state_path(root, state['id']), state)
    return {'status': 'blocked', 'id': state['id'], 'check': name, 'reason': reason.strip()}


def evaluate(root, state):
    issues, missing, errors, blocked = [], [], [], []
    changed_sources = [value for value in state['sources'] if fingerprint(root, value) != state['before'][value]]
    if not changed_sources:
        hint = ''
        if state.get('late_baseline_suspects'):
            hint = (' (these files had recent edits at begin: ' + ', '.join(state['late_baseline_suspects'])
                    + '; the baseline may not be the original state, so this result cannot be trusted)')
        issues.append('No source file of this change has changed' + hint)
    for doc in state['documents']:
        value = doc['path']
        current = fingerprint(root, value)
        if doc['action'] == 'update' and (current is None or current == state['before'][value]):
            issues.append(f'Document to be synchronized has not been updated: {value}')
        if doc['action'] == 'keep' and current != state['before'][value]:
            issues.append(f'Document to be kept has changed: {value}')
    for value in state['protected']:
        if fingerprint(root, value) != state['before'][value]:
            issues.append(f'Protected path has changed: {value}')
    changed_data, rewritten_data = data_changes(root, state)
    for value in changed_data:
        issues.append(f'Business data was changed during this change but is not in its scope: {value}; restore it first, then tell the user what happened')
    for value in unreceipted_commands(root, state):
        issues.append(f'Command in the verification record has no run receipt: {value}; run it with run-check --extra, or state "not run"')
    for value in unvalidated_completion(root, state):
        issues.append(f'{value} is marked completed, but there is no passing receipt of validate_feature_specs.py --require-complete')
    for name in state['required_checks']:
        receipt = state['checks'].get(name)
        if receipt is None:
            missing.append(f'Check not executed: {name}')
            continue
        if receipt.get('execution') == 'blocked':
            blocked.append(f'Check blocked (environment, not a behavior failure): {name}: {receipt.get("reason", "")}')
            continue
        if receipt.get('execution') != 'ran':
            errors.append(f'Check did not execute normally: {name}: {receipt.get("error", "unknown error")}')
            continue
        if receipt['exit_code'] != 0:
            issues.append(f'Check failed: {name}, exit code {receipt["exit_code"]}')
        if not receipt['inputs_unchanged_during_check']:
            issues.append(f'Inputs changed while the check was running: {name}')
        if {p: fingerprint(root, p) for p in receipt['inputs']} != receipt['inputs']:
            issues.append(f'Check evidence is out of date: {name}')
        if fingerprint(root, receipt['output_path']) != receipt['output_sha256']:
            issues.append(f'Check output is missing or has been altered: {name}')
    status = ('error' if errors else 'fail' if issues else 'blocked' if blocked
              else 'not_run' if missing else 'pass')
    result = {'status': status, 'id': state['id'], 'issues': issues + blocked + missing + errors,
              'changed_sources': changed_sources, 'document_decisions': state['documents'],
              'semantic_alignment': 'requires_agent_review'}
    if rewritten_data:
        result['warnings'] = ['These business data files were written during this change; their content now equals the starting state: ' + ', '.join(rewritten_data)
                              + '. Say so in the verification record and in the reply; do not claim they were untouched.']
    return result


def _tail(root, relative, lines):
    try:
        text = safe_path(root, relative).read_bytes().decode('utf-8', errors='replace')
    except OSError:
        return None, False
    rows = text.rstrip('\n').split('\n') if text.strip() else []
    return '\n'.join(rows[-lines:]), len(rows) > lines


def render_record(root, state, lines=20):
    """Markdown verification record whose evidence section comes only from saved run receipts."""
    result = evaluate(root, state)
    out = [f'## Change {state["id"]}', '',
           f'- User words / request: {state["request"]}',
           f'- Record generated: {stamp()}, by `maintenance.py record` from run receipts.',
           f'- Current check result: `{result["status"]}`' + (f' ({"; ".join(result["issues"])})' if result['issues'] else ''),
           '', '### Checks Actually Run (generated, do not edit)', '']
    for name in state['required_checks'] + [n for n, r in state['checks'].items() if r.get('extra')]:
        receipt = state['checks'].get(name)
        if receipt is None:
            out += [f'- **{name}**: not run.', '']
            continue
        if receipt.get('execution') == 'blocked':
            out += [f'- **{name}**: blocked (environment, not a behavior failure): {receipt.get("reason", "")}, recorded at {receipt.get("recorded_at", "")}.', '']
            continue
        command = ' '.join(receipt.get('argv', []))
        status = receipt.get('execution')
        header = (f'- **{name}**: `{command}` -> exit code {receipt.get("exit_code")}, execution {status}, '
                  f'finished at {receipt.get("finished_at", "")}, inputs {"unchanged" if receipt.get("inputs_unchanged_during_check") else "changed"} during the check.')
        out.append(header)
        if receipt.get('external_scripts'):
            out.append('  WARNING: the check script is outside the project or inside the runtime directory, so others cannot re-run it: ' + ', '.join(receipt['external_scripts']))
        excerpt, cut = _tail(root, receipt.get('output_path', ''), lines)
        if excerpt is None:
            out += ['  Output log missing.', '']
            continue
        label = f'Output (last {lines} lines, earlier lines omitted)' if cut else 'Output (verbatim)'
        out += [f'  {label}:', '', '  ```text'] + [f'  {row}' for row in excerpt.split('\n')] + ['  ```', '']
    out += ['### Scope of Changes (generated)', '']
    for value in state['sources']:
        changed = fingerprint(root, value) != state['before'][value]
        out.append(f'- `{value}`: {"modified" if changed else "unchanged"}')
    if state.get('late_baseline_suspects'):
        out.append('- WARNING: begin ran after an edit: ' + ', '.join(state['late_baseline_suspects'])
                   + ' modified within ' + str(RECENT_MINUTES) + ' minutes before begin; the baseline may not be the original state and "unchanged" above cannot be trusted')
    for doc in state['documents']:
        out.append(f'- `{doc["path"]}`: decision {doc["action"]}, reason: {doc["reason"]}')
    for value in state['protected']:
        out.append(f'- `{value}`: protected path, {"unchanged" if fingerprint(root, value) == state["before"][value] else "changed"}')
    changed_data, rewritten_data = data_changes(root, state)
    for value in changed_data:
        out.append(f'- WARNING: `{value}`: business data, changed during this change and not in its scope')
    for value in rewritten_data:
        out.append(f'- WARNING: `{value}`: business data, written during this change; its content now equals the starting state')
    if state.get('watched_data') and not changed_data and not rewritten_data:
        out.append(f'- Business data, {len(state["watched_data"])} files: not written during this change')
    caller_rows = [f'[{item["direction"]}] {item["search"]}' for item in state.get('callers', [])]
    if not caller_rows:
        caller_rows = ['(declared at begin: this change has no shared callers: ' + state.get('callers_note', '') + ')']
    out += ['', PENDING + ' (only cite checks listed above; for anything not run write "not run, from reading the code")', '',
            '**Step -> user words**', '', '| Step | Matching user words |', '|---|---|', '| | |', '',
            '**Shared callers**', '',
            'Search commands (declared at begin; references = who uses the changed files, targets = all entry points of what the change jumps to or calls; paste the commands and matching lines verbatim after running them):',
            '', '```text'] + caller_rows + ['```', '',
            'Matching lines (verbatim):', '', '```text', '', '```', '',
            '| Caller | Regression method (name of a check above) | Result, or why it was not verified |', '|---|---|---|', '| | | |', '',
            '**Not verified**', '', '- ', '',
            '**Conclusion**', '', '- ', '']
    return '\n'.join(out)


def refresh_record(root, state, lines):
    """Regenerate the receipt-based part and keep the part filled in by hand."""
    value = state.get('record_path')
    path = safe_path(root, value) if value else None
    if not path or not path.is_file():
        raise ValueError('no verification record yet; create one with record --out first')
    text = path.read_text(encoding='utf-8')
    section = change_section(text, state['id'])
    if not section or PENDING not in text[section[0]:section[1]]:
        raise ValueError('the section of this change was not found in the verification record')
    body = text[section[0]:section[1]]
    fresh = render_record(root, state, lines)
    merged = fresh[:fresh.index(PENDING)] + body[body.index(PENDING):]
    path.write_text(text[:section[0]] + merged + text[section[1]:], encoding='utf-8')
    return {'status': 'refreshed', 'id': state['id'], 'record': value}


def write_record(root, state, out_value, lines):
    text = render_record(root, state, lines)
    if not out_value:
        return {'status': 'rendered', 'id': state['id'], 'markdown': text}
    path = safe_path(root, out_value)
    if path.exists() and not path.is_file():
        raise ValueError('the verification record path is not a file')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        existing = path.read_text(encoding='utf-8')
        if f'## Change {state["id"]}\n' in existing:
            raise ValueError('the verification record already has a section for this change; edit its "To Fill In" part, or delete the old section and generate again')
        path.write_text(existing.rstrip('\n') + '\n\n' + text + '\n', encoding='utf-8')
        action = 'appended'
    else:
        path.write_text(f'# Verification Record\n\n{text}\n', encoding='utf-8')
        action = 'created'
    state['record_path'] = path.relative_to(root).as_posix()
    write_json(state_path(root, state['id']), state)
    return {'status': action, 'id': state['id'], 'record': path.relative_to(root).as_posix()}


def hook(root, event):
    if not isinstance(event, dict):
        raise ValueError('hook input must be a JSON object')
    if event.get('hook_event_name') != 'Stop' or not event.get('session_id'):
        return None
    if event.get('cwd') and not Path(event['cwd']).resolve().is_relative_to(root):
        return None
    active = []
    for path in safe_path(root, f'{runtime(root)}/runs').glob('*.json'):
        state = json.loads(path.read_text(encoding='utf-8'))
        if state.get('session_id') == event['session_id'] and state.get('state') == 'open':
            active.append(read_state(root, state['id']))
    if not active:
        return None
    if len(active) != 1:
        return {'systemMessage': 'Project maintenance check error: this session has several active changes; none was chosen automatically.'}
    state = active[0]
    result = evaluate(root, state)
    if result['status'] == 'pass':
        return None
    message = f'Project maintenance check {result["status"]} ({state["id"]}): ' + '; '.join(result['issues'])
    if result['status'] != 'fail' or event.get('stop_hook_active'):
        return {'systemMessage': message}
    # Exact failure state blocks at most once. Cache creation is atomic across concurrent handlers.
    current = {value: fingerprint(root, value) for value in state['before']}
    key = digest(json.dumps([state['id'], result['issues'], current], sort_keys=True).encode())
    marker = safe_path(root, f'{runtime(root)}/blocks/{state["id"]}-{key}')
    marker.parent.mkdir(parents=True, exist_ok=True)
    try:
        with marker.open('x', encoding='utf-8') as stream:
            stream.write(stamp())
    except FileExistsError:
        return {'systemMessage': message + '; already reported, not blocking again.'}
    return {'decision': 'block', 'reason': message}


def looks_mojibake(text):
    """UTF-8 text that was decoded with a Western code page on the way in (e.g. Windows PowerShell pipes)."""
    raw = bytearray()
    for ch in text:
        try:
            raw += ch.encode('cp1252')
        except UnicodeError:
            if ord(ch) > 0xff:  # Windows maps the 5 undefined cp1252 bytes to U+0081 etc.
                return False
            raw.append(ord(ch))
    try:
        repaired = raw.decode('utf-8')
    except UnicodeError:
        return False
    return repaired != text and any(ord(ch) > 0x2e7f for ch in repaired)


def read_json_input(path=None):
    # Hosts send UTF-8 JSON; do not depend on the console code page.
    raw = Path(path).read_bytes() if path else sys.stdin.buffer.read()
    text = raw.decode('utf-8-sig')
    if any(looks_mojibake(part) for part in re.findall(r'"((?:[^"\\]|\\.)*)"', text)):
        raise ValueError('the JSON input is garbled (common with Windows PowerShell pipes); save it as a UTF-8 file and pass it with --file')
    return json.loads(text)


def read_stdin_json():
    return read_json_input()


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for command in ['begin', 'run-check', 'block-check', 'check', 'record', 'finish', 'pause', 'resume', 'hook', 'backup', 'restore']:
        item = sub.add_parser(command)
        item.add_argument('--project', required=True)
        if command in ('backup', 'restore'):
            item.add_argument('--name', required=True, help='backup name: letters, digits, - and _')
        if command == 'backup':
            item.add_argument('--path', action='append', required=True, help='file or folder; repeatable')
        if command not in ('begin', 'hook', 'backup', 'restore'):
            item.add_argument('--id', required=True)
        if command == 'begin':
            item.add_argument('--file', help='UTF-8 JSON file with the change scope (instead of standard input)')
            item.add_argument('--session-id', default=os.environ.get('CODEX_THREAD_ID') or os.environ.get('CLAUDE_CODE_SESSION_ID'))
        if command == 'run-check':
            item.add_argument('--name', required=True)
            item.add_argument('--input', action='append', default=[])
            item.add_argument('--extra', action='store_true', help='record a manual verification that was not declared in begin')
            item.add_argument('--timeout', type=float, default=120)
            item.add_argument('argv', nargs=argparse.REMAINDER)
        if command == 'block-check':
            item.add_argument('--name', required=True)
            item.add_argument('--reason', required=True)
        if command == 'record':
            item.add_argument('--out', help='verification record file inside the project (created or appended)')
            item.add_argument('--lines', type=int, default=20, help='output lines kept per check')
            item.add_argument('--refresh', action='store_true', help='regenerate the receipt part, keep the part filled in by hand')
        if command == 'finish':
            item.add_argument('--review', required=True)
        if command == 'pause':
            item.add_argument('--reason', required=True)
    args = parser.parse_args()
    root = Path(args.project).resolve()
    try:
        if not root.is_dir():
            raise ValueError('project root does not exist')
        if args.command == 'begin':
            result = begin(root, read_json_input(args.file), args.session_id)
        elif args.command == 'hook':
            result = hook(root, read_stdin_json())
        elif args.command == 'backup':
            result = backup(root, args.path, args.name)
        elif args.command == 'restore':
            result = restore(root, args.name)
        else:
            state = read_state(root, args.id)
            if args.command == 'run-check':
                argv = args.argv[1:] if args.argv[:1] == ['--'] else args.argv
                result = run_check(root, state, args.name, argv, args.input, args.timeout, args.extra)
            elif args.command == 'record':
                result = refresh_record(root, state, args.lines) if args.refresh else write_record(root, state, args.out, args.lines)
            elif args.command == 'block-check':
                result = block_check(root, state, args.name, args.reason)
            elif args.command in ('check', 'finish'):
                result = evaluate(root, state)
                if args.command == 'finish':
                    require_open(state)
                    if not args.review.strip():
                        raise ValueError('finish needs a description of what was actually reviewed')
                    if result['status'] == 'pass':
                        state.update(state='completed', semantic_review=args.review, finished_at=stamp())
                        write_json(state_path(root, state['id']), state)
            elif args.command == 'pause':
                require_open(state)
                if not args.reason.strip():
                    raise ValueError('pause needs a reason')
                state.update(state='paused', pause_reason=args.reason)
                write_json(state_path(root, state['id']), state)
                result = {'status': 'paused', 'id': state['id']}
                unregistered = [item.split(': ', 1)[1] for item in evaluate(root, state)['issues'] if item.startswith('Check not executed')]
                if unregistered:
                    result['warnings'] = ['These required checks were neither run nor registered as blocked: ' + ', '.join(unregistered)
                                          + '. If the environment blocks them, register the reason with block-check before pausing.']
            else:
                if state['state'] != 'paused':
                    raise ValueError('only a paused change can be resumed')
                # Preserve one active scope per session even after a pause.
                for path in safe_path(root, f'{runtime(root)}/runs').glob('*.json'):
                    other = json.loads(path.read_text(encoding='utf-8'))
                    if state.get('session_id') and other['id'] != state['id'] and other.get('session_id') == state['session_id'] and other.get('state') == 'open':
                        raise ValueError('this session already has another active change')
                state.update(state='open')
                write_json(state_path(root, state['id']), state)
                result = {'status': 'resumed', 'id': state['id']}
    except (ValueError, OSError, KeyError, TypeError) as exc:
        result = {'systemMessage': f'Project maintenance check error: {exc}'} if args.command == 'hook' else {'status': 'error', 'error': str(exc)}
    if result is not None and result.get('status') == 'rendered':
        print(result['markdown'])
        return 0
    if result is not None:
        print(json.dumps(result, ensure_ascii=False))
    if args.command != 'hook' and result and result.get('status') in ('fail', 'blocked', 'not_run', 'error'):
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
