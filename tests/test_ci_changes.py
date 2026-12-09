"""Unit and real Git repository tests for the CI change qualifier."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from ci_changes import FLAGS, PROFILES, classify, qualify


class ClassificationTests(unittest.TestCase):
    def test_profiles(self):
        for profile in PROFILES:
            with self.subTest(profile=profile):
                self.assertTrue(classify(['README.md'], profile)['docs_changed'])
                self.assertFalse(classify(['README.md'], profile)['app_changed'])
                self.assertTrue(classify(['.github/workflows/ci.yml'], profile)['workflow_changed'])
                self.assertTrue(classify(['unknown.bin'], profile)['app_changed'])
                self.assertTrue(all(classify(['scripts/ci_changes.py'], profile)[f] for f in FLAGS))

    def test_mixed_and_nested(self):
        for profile in PROFILES:
            r = classify(['docs/guide.md', 'src/main.py', '.github/workflows/ci.yaml'], profile)
            self.assertTrue(all(r[f] for f in FLAGS))
        self.assertTrue(classify(['docs/contracts.json'], 'template-cli')['app_changed'])
        self.assertTrue(classify(['hub/example.py'], 'template-hub')['app_changed'])
        self.assertTrue(classify(['other/guide.md'], 'template-hub')['app_changed'])
        self.assertFalse(classify(['other/guide.md'], 'template-cli')['app_changed'])

    def test_empty_and_unknown_profile(self):
        self.assertTrue(all(classify([], 'portal')[f] for f in FLAGS))
        with self.assertRaises(ValueError):
            classify(['README.md'], 'unknown')


class GitTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.git('init', '-b', 'main')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'user.name', 'CI test')
        (self.repo / 'code.py').write_text('pass\n')
        self.base = self.commit()

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.repo, stderr=subprocess.DEVNULL).decode().strip()

    def commit(self):
        self.git('add', '-A')
        self.git('commit', '-m', 'test')
        return self.git('rev-parse', 'HEAD')

    def test_document_rename_from_code(self):
        self.git('mv', 'code.py', 'README.md')
        head = self.commit()
        r = qualify(self.repo, 'portal', 'push', self.base, head)
        self.assertTrue(r['app_changed'] and r['docs_changed'])
        self.assertEqual(r['file_count'], 2)

    def test_deletion(self):
        (self.repo / 'code.py').unlink()
        head = self.commit()
        self.assertTrue(qualify(self.repo, 'portal', 'push', self.base, head)['app_changed'])

    @unittest.skipIf(os.name == 'nt', 'Windows disallows newline in filenames')
    def test_weird_filename(self):
        (self.repo / 'name\nREADME.md.py').write_text('pass')
        head = self.commit()
        r = qualify(self.repo, 'portal', 'push', self.base, head)
        self.assertTrue(r['app_changed'])
        self.assertFalse(r['docs_changed'])
        self.assertEqual(r['file_count'], 1)

    def test_document_only(self):
        (self.repo / 'README.md').write_text('doc')
        head = self.commit()
        r = qualify(self.repo, 'portal', 'pull_request', self.base, head)
        self.assertFalse(r['app_changed'])
        self.assertTrue(r['docs_changed'])

    def test_fallbacks(self):
        for event, base, head in [('workflow_dispatch', self.base, self.base),
                                  ('push', '0'*40, self.base),
                                  ('push', '1'*40, self.base),
                                  ('push', '--help', self.base),
                                  ('push', self.base, '1'*40),
                                  ('push', self.base, self.base)]:
            with self.subTest(event=event, base=base, head=head):
                self.assertTrue(all(qualify(self.repo, 'portal', event, base, head)[f] for f in FLAGS))

    def test_merge_checkout(self):
        self.git('checkout', '-b', 'feature')
        (self.repo / 'README.md').write_text('doc')
        self.commit()
        self.git('checkout', 'main')
        (self.repo / 'main.py').write_text('pass')
        base = self.commit()
        self.git('merge', '--no-ff', 'feature', '-m', 'merge')
        head = self.git('rev-parse', 'HEAD')
        result = qualify(self.repo, 'portal', 'pull_request', base, head)
        self.assertTrue(result['docs_changed'])
        self.assertFalse(result['app_changed'])

    def test_cli_output(self):
        output = self.repo / 'output.txt'
        script = Path(__file__).resolve().parents[1] / 'scripts' / 'ci_changes.py'
        result = subprocess.run([sys.executable, str(script), '--repo', str(self.repo),
                                 '--profile', 'portal', '--event', 'workflow_dispatch',
                                 '--github-output', str(output)], check=True, capture_output=True)
        self.assertIn(b'manual_or_unknown_event', result.stdout)
        self.assertEqual(output.read_text().splitlines(), [f'{flag}=true' for flag in FLAGS])

    def test_divergence(self):
        self.git('checkout', '-b', 'side')
        (self.repo / 'side.md').write_text('side')
        side = self.commit()
        self.git('checkout', 'main')
        (self.repo / 'main.md').write_text('main')
        head = self.commit()
        self.assertTrue(all(qualify(self.repo, 'portal', 'pull_request', side, head)[f] for f in FLAGS))


if __name__ == '__main__':
    unittest.main()
