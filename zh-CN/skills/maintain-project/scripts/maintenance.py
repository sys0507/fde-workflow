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
        raise ValueError('路径必须是项目内的非空相对路径')
    path = root / value
    if not path.resolve().is_relative_to(root) or path.resolve() == root:
        raise ValueError(f'路径不能指向项目外或项目根: {value}')
    return path


def fingerprint(root, value, ancestors=()):
    path = safe_path(root, value)
    if not path.exists():
        return None
    if path.is_file():
        return digest(path.read_bytes())
    if not path.is_dir():
        raise ValueError(f'不支持的文件类型: {value}')
    resolved = path.resolve()
    if resolved in ancestors:
        raise ValueError(f'检查输入包含循环目录链接: {value}')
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
        raise ValueError('变更 ID 和检查名仅允许字母、数字、下划线及连字符，最长80字符')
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
        raise ValueError('运行记录版本或项目不匹配')
    return result


def ensure_ignore(root):
    path = safe_path(root, '.gitignore')
    content = path.read_text(encoding='utf-8') if path.exists() else ''
    rule = f'/{runtime(root)}/'
    if rule not in content.splitlines():
        path.write_text(content + ('\n' if content and not content.endswith('\n') else '') + rule + '\n', encoding='utf-8')


CALLER_DIRECTIONS = ('references', 'targets')
RECENT_MINUTES = 15
LATE_BASELINE = ('以下实现文件在 {minutes} 分钟内被修改过：{paths}。begin 必须在第一次修改之前运行；'
                 '如果这些修改属于本轮，基线已经不是改前状态，check 的“没有变化”结论不可信，需要在验证记录里如实写明。')


def validate_callers(scope):
    """Shared callers must be declared up front: search commands for both directions, or an explicit reason."""
    callers = scope.get('callers')
    note = str(scope.get('callers_note', '')).strip()
    if not isinstance(callers, list):
        raise ValueError('需要声明共用调用方的搜索：callers 是数组，每项含 direction（references 或 targets）和 search（实际命令）；'
                         '确实没有共享入口时写 "callers": [] 并在 callers_note 说明理由')
    if not callers:
        if not note:
            raise ValueError('callers 为空时需要 callers_note 说明为什么本轮改动没有共用调用方')
        return []
    seen = set()
    for item in callers:
        if not isinstance(item, dict) or item.get('direction') not in CALLER_DIRECTIONS or not str(item.get('search', '')).strip():
            raise ValueError('callers 每项需要 direction（references 或 targets）和实际的 search 命令')
        seen.add(item['direction'])
    if seen != set(CALLER_DIRECTIONS) and not note:
        raise ValueError('callers 需要同时覆盖 references（被改文件的引用方）和 targets（改动跳向或调用的目标的所有入口）；'
                         '只有一个方向时在 callers_note 说明另一个方向为什么不适用')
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
        raise ValueError('该备份名已存在；换一个 --name，不覆盖已有备份')
    files = []
    for value in paths:
        source = safe_path(root, value)
        if not source.exists():
            raise ValueError(f'要备份的路径不存在: {value}')
        for path in ([source] if source.is_file() else sorted(p for p in source.rglob('*') if p.is_file())):
            files.append(path.relative_to(root).as_posix())
    if not files:
        raise ValueError('没有可备份的文件')
    manifest = {'schema_version': 1, 'created_at': stamp(), 'files': {}}
    for value in dict.fromkeys(files):
        target = folder / 'files' / value
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / value, target)
        manifest['files'][value] = digest(target.read_bytes())
        if manifest['files'][value] != digest((root / value).read_bytes()):
            raise ValueError(f'备份内容与原文件不一致: {value}')
    write_json(folder / 'manifest.json', manifest)
    ignore_backups(root)
    script = Path(__file__).resolve()
    return {'status': 'backed_up', 'name': label, 'location': folder.relative_to(root).as_posix(),
            'files': len(manifest['files']),
            'restore_command': f'python "{script}" restore --project "{root}" --name {label}',
            'manual_restore': f'把 {folder.relative_to(root).as_posix()}/files/ 下的文件按原相对路径复制回项目根'}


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
            raise ValueError(f'备份文件缺失或已损坏，未恢复任何文件: {value}')
    for value in manifest['files']:
        target = safe_path(root, value)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(folder / 'files' / value, target)
    return {'status': 'restored', 'name': label, 'files': len(manifest['files'])}


# --- commands quoted in a verification record must have a receipt ---------------------------------------------
PENDING = '### 待填写'
RUNNERS = {'python', 'py', 'python3', 'pytest', 'node', 'npm', 'npx', 'pnpm', 'yarn', 'java', 'mvn', 'gradle',
           'dotnet', 'go', 'cargo', 'curl'}
NOT_RUN_WORDS = ('未运行', '没有运行', '未单独运行', '按读代码', '推断', '补测', '复核', '建议', '受阻', '待运行')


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
        if any(word in line for word in NOT_RUN_WORDS):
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
        if token in ('...', '…', '……') or token.startswith('<'):
            break
        prefix.append(token)
    return any(prefix == run[i:i + len(prefix)] for run in receipts for i in range(len(run) - len(prefix) + 1))


def change_section(text, change_id):
    start = text.find(f'## 变更 {change_id}\n')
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
        raise ValueError('变更范围必须是 JSON 对象')
    change_id = valid_id(scope.get('id'))
    if state_path(root, change_id).exists():
        raise ValueError('该变更 ID 已存在；不得覆盖基线或历史结果')
    if not isinstance(scope.get('request'), str) or not scope['request'].strip():
        raise ValueError('需要本轮需求说明')
    sources = scope.get('sources', [])
    documents = scope.get('documents', [])
    protected = scope.get('protected', [])
    checks = scope.get('checks', [])
    if not isinstance(sources, list) or not sources:
        raise ValueError('需要至少一个本轮实现文件')
    if not isinstance(documents, list) or not isinstance(protected, list):
        raise ValueError('documents 和 protected 必须是数组')
    if not isinstance(checks, list) or not checks or len(checks) != len(set(checks)):
        raise ValueError('需要不重复的实际检查名')
    for name in checks:
        valid_id(name)
    callers = validate_callers(scope)
    doc_paths = []
    for doc in documents:
        if not isinstance(doc, dict) or doc.get('action') not in ('update', 'keep') or not str(doc.get('reason', '')).strip():
            raise ValueError('文档需明确 path、update/keep 决定及理由')
        doc_paths.append(doc['path'])
    paths = sources + doc_paths
    if len(paths) != len(set(paths)):
        raise ValueError('实现和文档路径不能重复')
    for value in paths:
        path = safe_path(root, value)
        if path.exists() and not path.is_file():
            raise ValueError(f'实现与文档范围应列具体文件: {value}')
        for boundary in protected:
            if path.resolve().is_relative_to(safe_path(root, boundary).resolve()):
                raise ValueError(f'修改范围与保护路径重叠: {value}')
    undecided = undecided_evals(root, doc_paths)
    if undecided:
        raise ValueError('项目已有验收用例（' + '、'.join(undecided) + '），documents 里至少要列出一个相关套件，'
                         '写明 update 或 keep 及理由；新增或改变了可观察行为时通常是 update')
    if session_id:
        for path in safe_path(root, f'{runtime(root)}/runs').glob('*.json'):
            prior = json.loads(path.read_text(encoding='utf-8'))
            if prior.get('session_id') == session_id and prior.get('state') == 'open':
                raise ValueError('同一会话已有活动变更；先完成或暂停，再开始新的范围')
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
        summary['warnings'] = [LATE_BASELINE.format(paths='、'.join(recent), minutes=RECENT_MINUTES)]
    return summary


def require_open(state):
    if state['state'] != 'open':
        raise ValueError('该变更不是活动状态')


def run_check(root, state, name, argv, inputs, timeout, extra=False):
    require_open(state)
    if name not in state['required_checks'] and not extra:
        raise ValueError('检查名不在本轮范围内；补充的手动核对加 --extra')
    if not argv:
        raise ValueError('缺少实际检查命令')
    selected = list(dict.fromkeys(state['sources'] + inputs))
    before = {value: fingerprint(root, value) for value in selected}
    if any(before[value] is None for value in inputs):
        raise ValueError('额外声明的检查输入尚不存在')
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
        receipt.update(exit_code=None, execution='error', error='检查超时')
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
        outcome['warnings'] = ['检查脚本位于项目之外或运行目录内，他人无法复核：' + '、'.join(external)
                               + '。作为正式证据的脚本请放进项目测试目录（已有测试脚本能承接时在其中新增用例）后重新运行。']
    return outcome


def block_check(root, state, name, reason):
    """Record that a required check could not run for an environment reason (not a behavior failure)."""
    require_open(state)
    if name not in state['required_checks']:
        raise ValueError('检查名不在本轮范围内')
    if not reason.strip():
        raise ValueError('需要说明受阻原因')
    state['checks'][name] = {'execution': 'blocked', 'reason': reason.strip(), 'recorded_at': stamp()}
    write_json(state_path(root, state['id']), state)
    return {'status': 'blocked', 'id': state['id'], 'check': name, 'reason': reason.strip()}


def evaluate(root, state):
    issues, missing, errors, blocked = [], [], [], []
    changed_sources = [value for value in state['sources'] if fingerprint(root, value) != state['before'][value]]
    if not changed_sources:
        hint = ''
        if state.get('late_baseline_suspects'):
            hint = ('（begin 时这些文件已有近期修改：' + '、'.join(state['late_baseline_suspects'])
                    + '；基线可能不是改前状态，该结论不可信）')
        issues.append('本轮实现文件没有变化' + hint)
    for doc in state['documents']:
        value = doc['path']
        current = fingerprint(root, value)
        if doc['action'] == 'update' and (current is None or current == state['before'][value]):
            issues.append(f'应同步的文档尚未更新: {value}')
        if doc['action'] == 'keep' and current != state['before'][value]:
            issues.append(f'应保留的文档发生变化: {value}')
    for value in state['protected']:
        if fingerprint(root, value) != state['before'][value]:
            issues.append(f'保护路径发生变化: {value}')
    changed_data, rewritten_data = data_changes(root, state)
    for value in changed_data:
        issues.append(f'业务数据在本轮被改动，且没有列入本轮范围: {value}；先恢复，再告诉用户发生了什么')
    for value in unreceipted_commands(root, state):
        issues.append(f'验证记录里的命令没有运行收据: {value}；用 run-check --extra 实际运行，或写明“未运行”')
    for value in unvalidated_completion(root, state):
        issues.append(f'{value} 已标为 completed，但没有 validate_feature_specs.py --require-complete 的通过收据')
    for name in state['required_checks']:
        receipt = state['checks'].get(name)
        if receipt is None:
            missing.append(f'未执行检查: {name}')
            continue
        if receipt.get('execution') == 'blocked':
            blocked.append(f'检查受阻（环境原因，非行为失败）: {name}: {receipt.get("reason", "")}')
            continue
        if receipt.get('execution') != 'ran':
            errors.append(f'检查未正常执行: {name}: {receipt.get("error", "未知错误")}')
            continue
        if receipt['exit_code'] != 0:
            issues.append(f'检查失败: {name}，退出状态 {receipt["exit_code"]}')
        if not receipt['inputs_unchanged_during_check']:
            issues.append(f'检查过程中输入发生变化: {name}')
        if {p: fingerprint(root, p) for p in receipt['inputs']} != receipt['inputs']:
            issues.append(f'检查证据已过期: {name}')
        if fingerprint(root, receipt['output_path']) != receipt['output_sha256']:
            issues.append(f'检查输出缺失或已改变: {name}')
    status = ('error' if errors else 'fail' if issues else 'blocked' if blocked
              else 'not_run' if missing else 'pass')
    result = {'status': status, 'id': state['id'], 'issues': issues + blocked + missing + errors,
              'changed_sources': changed_sources, 'document_decisions': state['documents'],
              'semantic_alignment': 'requires_agent_review'}
    if rewritten_data:
        result['warnings'] = ['以下业务数据在本轮被写过，内容现在与开始时相同：' + '、'.join(rewritten_data)
                              + '。在验证记录和答复里如实说明，不能写“未触碰”。']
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
    out = [f'## 变更 {state["id"]}', '',
           f'- 用户原话 / 本轮请求：{state["request"]}',
           f'- 记录生成：{stamp()}，由 `maintenance.py record` 根据运行收据生成。',
           f'- 当前检查结论：`{result["status"]}`' + (f'（{"；".join(result["issues"])}）' if result['issues'] else ''),
           '', '### 实际运行的检查（脚本生成，不要手改）', '']
    for name in state['required_checks'] + [n for n, r in state['checks'].items() if r.get('extra')]:
        receipt = state['checks'].get(name)
        if receipt is None:
            out += [f'- **{name}**：未运行。', '']
            continue
        if receipt.get('execution') == 'blocked':
            out += [f'- **{name}**：受阻（环境原因，非行为失败）：{receipt.get("reason", "")}，记录于 {receipt.get("recorded_at", "")}。', '']
            continue
        command = ' '.join(receipt.get('argv', []))
        status = receipt.get('execution')
        header = (f'- **{name}**：`{command}` → 退出码 {receipt.get("exit_code")}，执行状态 {status}，'
                  f'结束于 {receipt.get("finished_at", "")}，检查期间输入{"未变" if receipt.get("inputs_unchanged_during_check") else "发生变化"}。')
        out.append(header)
        if receipt.get('external_scripts'):
            out.append('  ⚠ 检查脚本位于项目之外或运行目录内，他人无法复核：' + '、'.join(receipt['external_scripts']))
        excerpt, cut = _tail(root, receipt.get('output_path', ''), lines)
        if excerpt is None:
            out += ['  输出日志缺失。', '']
            continue
        label = f'输出（最后 {lines} 行，前面已省略）' if cut else '输出（原样）'
        out += [f'  {label}：', '', '  ```text'] + [f'  {row}' for row in excerpt.split('\n')] + ['  ```', '']
    out += ['### 改动范围（脚本生成）', '']
    for value in state['sources']:
        changed = fingerprint(root, value) != state['before'][value]
        out.append(f'- `{value}`：{"已修改" if changed else "未变化"}')
    if state.get('late_baseline_suspects'):
        out.append('- ⚠ begin 晚于修改：' + '、'.join(state['late_baseline_suspects'])
                   + ' 在 begin 前 ' + str(RECENT_MINUTES) + ' 分钟内已被修改，基线可能不是改前状态，上面的“未变化”不可信')
    for doc in state['documents']:
        out.append(f'- `{doc["path"]}`：决定 {doc["action"]}，理由：{doc["reason"]}')
    for value in state['protected']:
        out.append(f'- `{value}`：保护路径，{"未变化" if fingerprint(root, value) == state["before"][value] else "发生变化"}')
    changed_data, rewritten_data = data_changes(root, state)
    for value in changed_data:
        out.append(f'- ⚠ `{value}`：业务数据，本轮被改动，且没有列入范围')
    for value in rewritten_data:
        out.append(f'- ⚠ `{value}`：业务数据，本轮被写过，内容现在与开始时相同')
    if state.get('watched_data') and not changed_data and not rewritten_data:
        out.append(f'- 业务数据 {len(state["watched_data"])} 个文件：本轮没有被写过')
    caller_rows = [f'[{item["direction"]}] {item["search"]}' for item in state.get('callers', [])]
    if not caller_rows:
        caller_rows = ['（begin 时声明本轮没有共用调用方：' + state.get('callers_note', '') + '）']
    out += ['', PENDING + '（只能引用上面已运行的检查；没有运行的写“按读代码判断”）', '',
            '**步骤 → 用户原话**', '', '| 步骤 | 对应的用户原话 |', '|---|---|', '| | |', '',
            '**共用调用方**', '',
            '搜索命令（begin 时声明；references＝被改文件的引用方，targets＝改动跳向或调用的目标的所有入口；运行后把命令与命中行原样贴入）：',
            '', '```text'] + caller_rows + ['```', '',
            '命中行（原样贴入）：', '', '```text', '', '```', '',
            '| 调用方 | 回归方法（写上面的检查名） | 结果或未验证原因 |', '|---|---|---|', '| | | |', '',
            '**未验证项**', '', '- ', '',
            '**结论**', '', '- ', '']
    return '\n'.join(out)


def refresh_record(root, state, lines):
    """Regenerate the receipt-based part and keep the part filled in by hand."""
    value = state.get('record_path')
    path = safe_path(root, value) if value else None
    if not path or not path.is_file():
        raise ValueError('还没有生成过验证记录；先用 record --out 生成')
    text = path.read_text(encoding='utf-8')
    section = change_section(text, state['id'])
    if not section or PENDING not in text[section[0]:section[1]]:
        raise ValueError('验证记录中找不到本变更的一节')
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
        raise ValueError('验证记录路径不是文件')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        existing = path.read_text(encoding='utf-8')
        if f'## 变更 {state["id"]}\n' in existing:
            raise ValueError('该验证记录中已有本变更的一节；更新时请编辑“待填写”部分，或删除旧节后重新生成')
        path.write_text(existing.rstrip('\n') + '\n\n' + text + '\n', encoding='utf-8')
        action = 'appended'
    else:
        path.write_text(f'# 验证记录\n\n{text}\n', encoding='utf-8')
        action = 'created'
    state['record_path'] = path.relative_to(root).as_posix()
    write_json(state_path(root, state['id']), state)
    return {'status': action, 'id': state['id'], 'record': path.relative_to(root).as_posix()}


def hook(root, event):
    if not isinstance(event, dict):
        raise ValueError('Hook 输入必须是 JSON 对象')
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
        return {'systemMessage': '项目维护检查 error：当前会话有多个活动变更，未自动选择。'}
    state = active[0]
    result = evaluate(root, state)
    if result['status'] == 'pass':
        return None
    message = f'项目维护检查 {result["status"]}（{state["id"]}）：' + '；'.join(result['issues'])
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
        return {'systemMessage': message + '；同一问题已报告，未重复阻断。'}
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
        raise ValueError('输入的 JSON 已经乱码（常见于 Windows PowerShell 管道）；把 JSON 存成 UTF-8 文件后用 --file 传入')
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
            raise ValueError('项目根不存在')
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
                        raise ValueError('收尾需要实际语义核对说明')
                    if result['status'] == 'pass':
                        state.update(state='completed', semantic_review=args.review, finished_at=stamp())
                        write_json(state_path(root, state['id']), state)
            elif args.command == 'pause':
                require_open(state)
                if not args.reason.strip():
                    raise ValueError('暂停需要原因')
                state.update(state='paused', pause_reason=args.reason)
                write_json(state_path(root, state['id']), state)
                result = {'status': 'paused', 'id': state['id']}
                unregistered = [item.split(': ', 1)[1] for item in evaluate(root, state)['issues'] if item.startswith('未执行检查')]
                if unregistered:
                    result['warnings'] = ['以下必需检查既没有运行也没有登记受阻：' + '、'.join(unregistered)
                                          + '。因环境受阻的请先用 block-check 登记原因，再 pause。']
            else:
                if state['state'] != 'paused':
                    raise ValueError('只能恢复暂停的变更')
                # Preserve one active scope per session even after a pause.
                for path in safe_path(root, f'{runtime(root)}/runs').glob('*.json'):
                    other = json.loads(path.read_text(encoding='utf-8'))
                    if state.get('session_id') and other['id'] != state['id'] and other.get('session_id') == state['session_id'] and other.get('state') == 'open':
                        raise ValueError('同一会话已有其他活动变更')
                state.update(state='open')
                write_json(state_path(root, state['id']), state)
                result = {'status': 'resumed', 'id': state['id']}
    except (ValueError, OSError, KeyError, TypeError) as exc:
        result = {'systemMessage': f'项目维护检查 error：{exc}'} if args.command == 'hook' else {'status': 'error', 'error': str(exc)}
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
