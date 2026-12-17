import importlib.util
import json
import os
import subprocess
from pathlib import Path
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/maintenance.py'
spec = importlib.util.spec_from_file_location('maintenance', SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class MaintenanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        for name, content in {'ui/app.txt': 'before', 'design/current.md': 'before',
                              'design/unchanged.md': 'keep', 'sources/customer.txt': 'raw'}.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8')
        self.scope = {'id': 'change-1', 'request': 'adjust existing UI', 'sources': ['ui/app.txt'],
                      'documents': [{'path': 'design/current.md', 'action': 'update', 'reason': 'behavior changed'},
                                    {'path': 'design/unchanged.md', 'action': 'keep', 'reason': 'not affected'}],
                      'protected': ['sources'], 'checks': ['behavior'],
                      'callers': [{'direction': 'references', 'search': 'grep -rn app ui'},
                                  {'direction': 'targets', 'search': 'grep -rn target ui'}]}
        m.begin(self.root, self.scope, 'session-a')

    def tearDown(self):
        self.temp.cleanup()

    def change(self, docs=True):
        (self.root / 'ui/app.txt').write_text('after', encoding='utf-8')
        if docs:
            (self.root / 'design/current.md').write_text('new behavior', encoding='utf-8')

    def run_actual_check(self):
        return m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior',
                           [sys.executable, '-c', "from pathlib import Path; assert Path('ui/app.txt').read_text(encoding='utf-8') == 'after'; print('behavior verified')"], [], 10)

    def result(self):
        return m.evaluate(self.root, m.read_state(self.root, 'change-1'))

    def test_real_check_and_document_sync_on_non_course_paths(self):
        self.change()
        self.assertEqual(self.run_actual_check()['status'], 'pass')
        self.assertEqual(self.result()['status'], 'pass')
        self.assertEqual((self.root / '.gitignore').read_text(encoding='utf-8'), '/.fde/maintenance/\n')
        self.assertTrue((self.root / '.fde/maintenance/runs/change-1.json').is_file())

    def test_missing_document_cannot_pass_with_successful_code_check(self):
        self.change(docs=False)
        self.run_actual_check()
        result = self.result()
        self.assertEqual(result['status'], 'fail')
        self.assertTrue(any('design/current.md' in item for item in result['issues']))

    def test_changed_source_invalidates_only_prior_evidence(self):
        self.change()
        self.run_actual_check()
        (self.root / 'ui/app.txt').write_text('later change', encoding='utf-8')
        self.assertTrue(any('evidence is out of date' in item for item in self.result()['issues']))

    def test_changed_linked_directory_input_invalidates_evidence(self):
        self.change()
        (self.root / 'data').mkdir()
        (self.root / 'inputs').mkdir()
        (self.root / 'data/sample.txt').write_text('expected', encoding='utf-8')
        (self.root / 'inputs/shared').symlink_to(self.root / 'data', target_is_directory=True)
        result = m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior',
                             [sys.executable, '-c', "from pathlib import Path; assert Path('inputs/shared/sample.txt').read_text(encoding='utf-8') == 'expected'"],
                             ['inputs'], 10)
        self.assertEqual(result['status'], 'pass')
        self.assertEqual(self.result()['status'], 'pass')
        (self.root / 'data/sample.txt').write_text('changed', encoding='utf-8')
        self.assertTrue(any('evidence is out of date' in item for item in self.result()['issues']))

    def test_cyclic_directory_input_is_rejected(self):
        (self.root / 'inputs').mkdir()
        (self.root / 'inputs/cycle').symlink_to(self.root / 'inputs', target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'cyclic directory link'):
            m.fingerprint(self.root, 'inputs')

    def test_authorized_source_removal_can_be_verified(self):
        (self.root / 'ui/app.txt').unlink()
        (self.root / 'design/current.md').write_text('removed feature', encoding='utf-8')
        result = m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior',
                             [sys.executable, '-c', "from pathlib import Path; assert not Path('ui/app.txt').exists()"], [], 10)
        self.assertEqual(result['status'], 'pass')
        self.assertEqual(self.result()['status'], 'pass')

    def test_protected_and_kept_documents_are_not_silently_changed(self):
        self.change()
        self.run_actual_check()
        (self.root / 'sources/customer.txt').write_text('overwritten', encoding='utf-8')
        (self.root / 'design/unchanged.md').write_text('unrelated change', encoding='utf-8')
        issues = self.result()['issues']
        self.assertTrue(any('Protected path' in item for item in issues))
        self.assertTrue(any('to be kept' in item for item in issues))

    def test_not_run_and_execution_error_are_not_success(self):
        self.change()
        self.assertEqual(self.result()['status'], 'not_run')
        result = m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior',
                             ['/does-not-exist/maintenance-test-tool'], [], 10)
        self.assertEqual(result['status'], 'error')
        self.assertEqual(self.result()['status'], 'error')

    def test_exit_status_overrules_success_words(self):
        self.change()
        result = m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior',
                             [sys.executable, '-c', "print('PASS'); raise SystemExit(3)"], [], 10)
        self.assertEqual(result['status'], 'fail')
        self.assertEqual(self.result()['status'], 'fail')

    def test_hook_is_scoped_and_does_not_loop_or_write_business_files(self):
        self.change(docs=False)
        self.run_actual_check()
        before = {p: m.fingerprint(self.root, p) for p in ['ui/app.txt', 'design/current.md', 'sources']}
        self.assertIsNone(m.hook(self.root, {'hook_event_name': 'Stop', 'session_id': 'other-session'}))
        self.assertIsNone(m.hook(self.root, {'hook_event_name': 'Stop', 'session_id': 'session-a', 'cwd': '/another-project'}))
        event = {'hook_event_name': 'Stop', 'session_id': 'session-a'}
        self.assertEqual(m.hook(self.root, event)['decision'], 'block')
        self.assertNotIn('decision', m.hook(self.root, event))
        self.assertNotIn('decision', m.hook(self.root, {**event, 'stop_hook_active': True}))
        self.assertEqual(before, {p: m.fingerprint(self.root, p) for p in before})
        state = m.read_state(self.root, 'change-1')
        state['state'] = 'paused'
        m.write_json(m.state_path(self.root, 'change-1'), state)
        self.assertIsNone(m.hook(self.root, event))

    def test_duplicate_scope_and_outside_paths_do_not_reset_baseline(self):
        with self.assertRaises(ValueError):
            m.begin(self.root, self.scope, 'session-a')
        self.assertEqual(m.read_state(self.root, 'change-1')['before']['ui/app.txt'], m.digest(b'before'))
        with self.assertRaises(ValueError):
            m.begin(self.root, {**self.scope, 'id': 'outside', 'sources': ['../outside.txt']}, 'session-b')

    def test_legacy_runtime_directory_is_reused(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            (root / '.codex/maintenance').mkdir(parents=True)
            (root / 'app.txt').write_text('before', encoding='utf-8')
            result = m.begin(root, {**self.scope, 'sources': ['app.txt'], 'documents': [], 'protected': []}, None)
            self.assertEqual(result['record'], '.codex/maintenance/runs/change-1.json')
            self.assertFalse((root / '.fde').exists())

    def cli(self, *args, payload=None, env=None):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=payload,
                              capture_output=True, env=env, check=False)

    def test_cli_hook_accepts_claude_code_stop_payload_in_utf8(self):
        self.change(docs=False)
        payload = {'session_id': 'session-a', 'transcript_path': str(self.root / '\u4f1a\u8bdd.jsonl'),
                   'cwd': str(self.root), 'hook_event_name': 'Stop', 'stop_hook_active': False}
        result = self.cli('hook', '--project', str(self.root),
                          payload=json.dumps(payload, ensure_ascii=False).encode('utf-8'))
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout.decode('utf-8'))
        self.assertEqual(output['decision'], 'block')
        self.assertIn('Project maintenance check', output['reason'])

    def test_begin_binds_claude_code_session_from_environment(self):
        env = {k: v for k, v in os.environ.items() if k not in ('CODEX_THREAD_ID', 'CLAUDE_CODE_SESSION_ID')}
        env['CLAUDE_CODE_SESSION_ID'] = 'claude-session'
        scope = {**self.scope, 'id': 'change-2'}
        result = self.cli('begin', '--project', str(self.root),
                          payload=json.dumps(scope).encode('utf-8'), env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(m.read_state(self.root, 'change-2')['session_id'], 'claude-session')

    def test_begin_reads_scope_from_utf8_file(self):
        scope = {**self.scope, 'id': 'change-3', 'request': '\u4fee\u590d\u5468\u62a5\u8d1f\u6570'}
        path = self.root / 'scope.json'
        path.write_text(json.dumps(scope, ensure_ascii=False), encoding='utf-8')
        result = self.cli('begin', '--project', str(self.root), '--file', str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(m.read_state(self.root, 'change-3')['request'], '\u4fee\u590d\u5468\u62a5\u8d1f\u6570')

    def test_begin_rejects_scope_garbled_by_a_console_pipe(self):
        scope = {**self.scope, 'id': 'change-4', 'request': ''.join(chr(byte) if 0x80 <= byte < 0xa0 and bytes([byte]).decode('cp1252', 'replace') == '\ufffd' else bytes([byte]).decode('cp1252') for byte in '\u4fee\u590d\u5468\u62a5\u8d1f\u6570'.encode('utf-8'))}
        result = self.cli('begin', '--project', str(self.root),
                          payload=json.dumps(scope, ensure_ascii=False).encode('utf-8'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('--file', result.stdout.decode('utf-8') + result.stderr.decode('utf-8'))
        self.assertFalse(m.looks_mojibake('caf\u00e9 \u4fee\u590d na\u00efve'))

    def test_environment_blocked_check_is_not_reported_as_behavior_failure(self):
        self.change()
        blocked = m.block_check(self.root, m.read_state(self.root, 'change-1'), 'behavior',
                                'node_modules is missing and installing over the network is not allowed')
        self.assertEqual(blocked['status'], 'blocked')
        result = self.result()
        self.assertEqual(result['status'], 'blocked')
        self.assertTrue(any('environment' in item for item in result['issues']))
        # The stop hook reports a blocked check but does not force the agent to continue.
        self.assertNotIn('decision', m.hook(self.root, {'hook_event_name': 'Stop', 'session_id': 'session-a'}))
        # A later real run replaces the blocked record.
        self.assertEqual(self.run_actual_check()['status'], 'pass')
        self.assertEqual(self.result()['status'], 'pass')

    def test_behavior_failure_outranks_blocked_check(self):
        self.change(docs=False)
        m.block_check(self.root, m.read_state(self.root, 'change-1'), 'behavior', 'browser unavailable')
        self.assertEqual(self.result()['status'], 'fail')

    def test_block_check_requires_scope_and_reason(self):
        state = m.read_state(self.root, 'change-1')
        with self.assertRaises(ValueError):
            m.block_check(self.root, state, 'unknown-check', 'x')
        with self.assertRaises(ValueError):
            m.block_check(self.root, state, 'behavior', '  ')

    def test_cli_block_check_exit_status(self):
        self.change()
        result = self.cli('block-check', '--project', str(self.root), '--id', 'change-1',
                          '--name', 'behavior', '--reason', 'no browser available')
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout.decode('utf-8'))['status'], 'blocked')

    def test_record_evidence_comes_from_real_receipts(self):
        self.change()
        self.run_actual_check()
        result = m.write_record(self.root, m.read_state(self.root, 'change-1'), 'docs/verification/change.md', 20)
        self.assertEqual(result['status'], 'created')
        text = (self.root / 'docs/verification/change.md').read_text(encoding='utf-8')
        self.assertIn('## Change change-1', text)
        self.assertIn('adjust existing UI', text)          # the request recorded at begin
        self.assertIn('exit code 0', text)
        self.assertIn('behavior verified', text)            # actual output of the check, not a summary
        self.assertIn('`ui/app.txt`: modified', text)
        self.assertIn('`sources`: protected path, unchanged', text)
        self.assertIn('### To Fill In', text)

    def test_record_marks_missing_and_blocked_checks(self):
        state = m.read_state(self.root, 'change-1')
        self.assertIn('**behavior**: not run.', m.render_record(self.root, state))
        self.change()
        m.block_check(self.root, state, 'behavior', 'no browser available')
        text = m.render_record(self.root, m.read_state(self.root, 'change-1'))
        self.assertIn('blocked (environment, not a behavior failure): no browser available', text)
        self.assertIn('`blocked`', text)

    def test_record_appends_to_existing_file_and_refuses_duplicates(self):
        target = self.root / 'docs/verification/feature.md'
        target.parent.mkdir(parents=True)
        existing = '# Existing record\n\nold content stays\n'
        target.write_text(existing, encoding='utf-8')
        self.change()
        self.run_actual_check()
        result = m.write_record(self.root, m.read_state(self.root, 'change-1'), 'docs/verification/feature.md', 20)
        self.assertEqual(result['status'], 'appended')
        text = target.read_text(encoding='utf-8')
        self.assertTrue(text.startswith(existing))
        self.assertIn('## Change change-1', text)
        with self.assertRaises(ValueError):
            m.write_record(self.root, m.read_state(self.root, 'change-1'), 'docs/verification/feature.md', 20)

    def test_record_cli_prints_markdown_without_out(self):
        result = self.cli('record', '--project', str(self.root), '--id', 'change-1')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('## Change change-1', result.stdout.decode('utf-8'))

    # --- shared callers must be declared up front ---------------------------------------------

    def scope_without(self, change_id, **changes):
        scope = {**self.scope, 'id': change_id, **changes}
        for key in [k for k, v in changes.items() if v is None]:
            scope.pop(key)
        return scope

    def test_callers_are_required_and_must_cover_both_directions(self):
        with self.assertRaises(ValueError):
            m.begin(self.root, self.scope_without('no-callers', callers=None), None)
        with self.assertRaises(ValueError):
            m.begin(self.root, self.scope_without('empty-no-note', callers=[]), None)
        one_direction = [{'direction': 'references', 'search': 'grep -rn app ui'}]
        with self.assertRaises(ValueError):
            m.begin(self.root, self.scope_without('one-way', callers=one_direction), None)
        with self.assertRaises(ValueError):
            m.begin(self.root, self.scope_without('bad-direction', callers=[{'direction': 'both', 'search': 'x'}]), None)
        with self.assertRaises(ValueError):
            m.begin(self.root, self.scope_without('no-command', callers=[{'direction': 'references', 'search': ' '}]), None)
        # explicit, reasoned exceptions are accepted
        m.begin(self.root, self.scope_without('one-way-noted', callers=one_direction,
                                              callers_note='jumps to no target, only changes internal rendering'), None)
        m.begin(self.root, self.scope_without('none-noted', callers=[], callers_note='new standalone script without callers'), None)
        state = m.read_state(self.root, 'one-way-noted')
        self.assertEqual(state['callers_note'], 'jumps to no target, only changes internal rendering')

    def test_declared_callers_are_stored_and_prefilled_in_the_record(self):
        state = m.read_state(self.root, 'change-1')
        self.assertEqual([c['direction'] for c in state['callers']], ['references', 'targets'])
        text = m.render_record(self.root, state)
        self.assertIn('[references] grep -rn app ui', text)
        self.assertIn('[targets] grep -rn target ui', text)
        m.begin(self.root, self.scope_without('none-noted', callers=[], callers_note='new standalone script without callers'), None)
        self.assertIn('no shared callers: new standalone script', m.render_record(self.root, m.read_state(self.root, 'none-noted')))

    # --- begin must precede the first modification -------------------------------------------

    def test_begin_warns_when_sources_were_modified_just_before_begin(self):
        old = time.time() - 3600
        for path in self.root.rglob('*'):
            if path.is_file() and path.name != 'app.txt':
                os.utime(path, (old, old))
        fresh = m.begin(self.root, self.scope_without('late'), None)
        self.assertIn('ui/app.txt', fresh['warnings'][0])
        state = m.read_state(self.root, 'late')
        self.assertEqual(state['late_baseline_suspects'], ['ui/app.txt'])
        unchanged = m.evaluate(self.root, state)
        self.assertTrue(any('No source file of this change has changed' in item and 'may not be the original state' in item for item in unchanged['issues']))
        self.assertIn('begin ran after an edit', m.render_record(self.root, state))

    def test_begin_is_quiet_when_sources_are_old(self):
        old = time.time() - 3600
        os.utime(self.root / 'ui/app.txt', (old, old))
        quiet = m.begin(self.root, self.scope_without('early'), None)
        self.assertNotIn('warnings', quiet)
        self.assertNotIn('late_baseline_suspects', m.read_state(self.root, 'early'))

    # --- pause must not hide unregistered checks ----------------------------------------------

    def test_pause_warns_about_checks_that_are_neither_run_nor_blocked(self):
        paused = json.loads(self.cli('pause', '--project', str(self.root), '--id', 'change-1',
                                     '--reason', 'waiting for the user').stdout.decode('utf-8'))
        self.assertEqual(paused['status'], 'paused')
        self.assertIn('behavior', paused['warnings'][0])
        self.assertIn('block-check', paused['warnings'][0])
        self.cli('resume', '--project', str(self.root), '--id', 'change-1')
        m.block_check(self.root, m.read_state(self.root, 'change-1'), 'behavior', 'no browser available')
        again = json.loads(self.cli('pause', '--project', str(self.root), '--id', 'change-1',
                                    '--reason', 'blocked by the environment').stdout.decode('utf-8'))
        self.assertEqual(again['status'], 'paused')
        self.assertNotIn('warnings', again)

    # --- evidence scripts must live in the project --------------------------------------------

    def test_run_check_flags_scripts_outside_the_project_or_in_the_runtime_directory(self):
        self.change()
        with tempfile.TemporaryDirectory() as outside:
            script = Path(outside) / 'check.py'
            script.write_text("print('ok')", encoding='utf-8')
            flagged = m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior', [sys.executable, str(script)], [], 20)
            self.assertEqual(flagged['status'], 'pass')
            self.assertEqual(flagged['receipt']['external_scripts'], [str(script)])
            self.assertIn('others cannot re-run it', flagged['warnings'][0])
            self.assertIn('outside the project', m.render_record(self.root, m.read_state(self.root, 'change-1')))
        runtime_script = self.root / '.fde/maintenance/scratch.py'
        runtime_script.parent.mkdir(parents=True, exist_ok=True)
        runtime_script.write_text("print('ok')", encoding='utf-8')
        in_runtime = m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior', [sys.executable, str(runtime_script)], [], 20)
        self.assertIn('warnings', in_runtime)
        inside = self.root / 'tests/check_behavior.py'
        inside.parent.mkdir(parents=True, exist_ok=True)
        inside.write_text("print('ok')", encoding='utf-8')
        clean = m.run_check(self.root, m.read_state(self.root, 'change-1'), 'behavior', [sys.executable, str(inside)], [], 20)
        self.assertNotIn('warnings', clean)
        self.assertNotIn('external_scripts', clean['receipt'])


    # --- guards added after the third held-out round ---

    def open_state(self):
        return m.read_state(self.root, 'change-1')

    def write_filled_record(self, filled):
        m.write_record(self.root, self.open_state(), 'verification.md', 20)
        path = self.root / 'verification.md'
        path.write_text(path.read_text(encoding='utf-8') + '\n' + filled + '\n', encoding='utf-8')
        return [item for item in self.result()['issues'] if 'has no run receipt' in item]

    def test_command_in_record_without_receipt_blocks_finish(self):
        self.change()
        self.run_actual_check()
        problems = self.write_filled_record('Manually ran `python cli.py --today 2026-11-21 borrow E-03 ... ...`, due date 2026-11-30')
        self.assertEqual(len(problems), 1)
        self.assertIn('borrow E-03', problems[0])

    def test_extra_run_gives_the_receipt_even_with_another_path_spelling(self):
        (self.root / 'tool.py').write_text("print('ok')\n", encoding='utf-8')
        self.change()
        self.run_actual_check()
        state = self.open_state()
        with self.assertRaises(ValueError):
            m.run_check(self.root, state, 'manual', [sys.executable, 'tool.py', 'list'], [], 10)
        m.run_check(self.root, state, 'manual', [sys.executable, 'tool.py', 'list'], [], 10, extra=True)
        self.assertEqual(self.write_filled_record('Manually ran `py -3 backend/tool.py list`, output ok'), [])
        self.assertIn('**manual**', (self.root / 'verification.md').read_text(encoding='utf-8'))

    def test_commands_declared_as_not_run_are_accepted(self):
        self.change()
        self.run_actual_check()
        self.assertEqual(self.write_filled_record('`python export.py 2026-11` not run, from reading the code'), [])

    def test_refresh_keeps_the_hand_written_part(self):
        self.change(docs=False)
        m.write_record(self.root, self.open_state(), 'verification.md', 20)
        path = self.root / 'verification.md'
        path.write_text(path.read_text(encoding='utf-8') + 'hand-written note\n', encoding='utf-8')
        self.change()
        self.run_actual_check()
        m.refresh_record(self.root, self.open_state(), 20)
        text = path.read_text(encoding='utf-8')
        self.assertIn('Current check result: `pass`', text)
        self.assertIn('hand-written note', text)
        self.assertEqual(text.count('## Change change-1'), 1)

    def begin_with_data(self):
        data = self.root / 'app/data/loans.json'
        data.parent.mkdir(parents=True)
        data.write_text('[1]', encoding='utf-8')
        m.begin(self.root, {**self.scope, 'id': 'with-data', 'documents': []}, 'session-data')
        return data, lambda: m.evaluate(self.root, m.read_state(self.root, 'with-data'))

    def test_changed_business_data_is_an_issue(self):
        data, result = self.begin_with_data()
        data.write_text('[2]', encoding='utf-8')
        self.assertTrue(any('Business data was changed' in item for item in result()['issues']))

    def test_business_data_put_back_is_still_reported(self):
        data, result = self.begin_with_data()
        self.assertNotIn('warnings', result())
        data.write_text('[2]', encoding='utf-8')
        data.write_text('[1]', encoding='utf-8')
        os.utime(data, (time.time() + 5, time.time() + 5))
        self.assertIn('do not claim they were untouched', result()['warnings'][0])
        self.assertIn('written during this change', m.render_record(self.root, m.read_state(self.root, 'with-data')))

    def test_backup_restore_command_works_and_never_overwrites_a_backup(self):
        done = m.backup(self.root, ['sources', 'ui/app.txt'], 'before-delete')
        self.assertEqual(done['files'], 2)
        (self.root / 'sources/customer.txt').unlink()
        (self.root / 'ui/app.txt').write_text('broken', encoding='utf-8')
        result = self.cli('restore', '--project', str(self.root), '--name', 'before-delete')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual((self.root / 'sources/customer.txt').read_text(encoding='utf-8'), 'raw')
        self.assertEqual((self.root / 'ui/app.txt').read_text(encoding='utf-8'), 'before')
        with self.assertRaises(ValueError):
            m.backup(self.root, ['sources'], 'before-delete')

    def test_damaged_backup_restores_nothing(self):
        done = m.backup(self.root, ['ui/app.txt'], 'b1')
        (self.root / done['location'] / 'files/ui/app.txt').write_text('damaged', encoding='utf-8')
        (self.root / 'ui/app.txt').write_text('now', encoding='utf-8')
        with self.assertRaises(ValueError):
            m.restore(self.root, 'b1')
        self.assertEqual((self.root / 'ui/app.txt').read_text(encoding='utf-8'), 'now')

    def test_existing_evals_need_a_decision(self):
        (self.root / 'product/evals').mkdir(parents=True)
        (self.root / 'product/evals/F001.json').write_text('{}', encoding='utf-8')
        scope = {**self.scope, 'id': 'evals-1'}
        with self.assertRaisesRegex(ValueError, 'product/evals'):
            m.begin(self.root, scope, None)
        scope['documents'] = scope['documents'] + [{'path': 'product/evals/F001.json', 'action': 'keep', 'reason': 'behavior unchanged'}]
        self.assertEqual(m.begin(self.root, scope, None)['status'], 'begun')

    def test_completed_feature_needs_a_passing_validator_run(self):
        doc = {'path': 'docs/specs/F002-x/tasks.md', 'action': 'update', 'reason': 'status'}
        m.begin(self.root, {**self.scope, 'id': 'feature', 'documents': [doc]}, None)
        path = self.root / doc['path']
        path.parent.mkdir(parents=True)
        path.write_text('---\nstatus: completed\n---\n', encoding='utf-8')
        issues = m.evaluate(self.root, m.read_state(self.root, 'feature'))['issues']
        self.assertTrue(any('--require-complete' in item for item in issues))
        (self.root / 'validate_feature_specs.py').write_text('', encoding='utf-8')
        m.run_check(self.root, m.read_state(self.root, 'feature'), 'feature-docs',
                    [sys.executable, 'validate_feature_specs.py', '.', '--require-complete'], [], 10, extra=True)
        issues = m.evaluate(self.root, m.read_state(self.root, 'feature'))['issues']
        self.assertFalse(any('--require-complete' in item for item in issues))

    def test_freshly_copied_project_does_not_look_like_an_early_edit(self):
        for i in range(6):
            (self.root / f'ui/other{i}.txt').write_text('x', encoding='utf-8')
        self.assertNotIn('warnings', m.begin(self.root, {**self.scope, 'id': 'fresh', 'documents': []}, None))
        later = time.time()
        for path in self.root.rglob('*.txt'):
            os.utime(path, (later - 300, later - 300))
        os.utime(self.root / 'ui/app.txt', (later - 5, later - 5))
        self.assertIn('warnings', m.begin(self.root, {**self.scope, 'id': 'edited', 'documents': []}, None))

if __name__ == '__main__':
    unittest.main()
