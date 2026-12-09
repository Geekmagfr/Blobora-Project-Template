"""Conservative, dependency-free CI change qualification (CI-04.2)."""
import argparse
import json
import os
import re
import subprocess
from pathlib import Path

FLAGS = ('app_changed', 'docs_changed', 'workflow_changed')
PROFILES = ('template-cli', 'template-hub', 'portal', 'local-manager')
SHA = re.compile(r'(?:[0-9a-f]{40}|[0-9a-f]{64})\Z')
IMAGES = ('.png', '.jpg', '.jpeg', '.webp', '.svg')
HUB_DOC_NAMES = {'AGENTS.md', 'README.md', 'ROADMAP.md', 'CLAUDE.md', 'CHATGPT.md',
                 '.github/copilot-instructions.md', 'requirements-hub.txt'}


def full(reason):
    return {**dict.fromkeys(FLAGS, True), 'reason': reason, 'file_count': None}


def classify(paths, profile):
    if profile not in PROFILES:
        raise ValueError('unknown profile')
    result = dict.fromkeys(FLAGS, False)
    if not paths:
        return full('empty_diff')
    for path in paths:
        if path in ('scripts/ci_changes.py', 'tests/test_ci_changes.py'):
            result.update(dict.fromkeys(FLAGS, True))
        elif path.startswith(('.github/workflows/', '.forgejo/workflows/')) and path.endswith(('.yml', '.yaml')):
            result['workflow_changed'] = True
        elif profile.startswith('template-'):
            if path in HUB_DOC_NAMES or (path.startswith('mkdocs') and path.endswith('.yml')):
                result['docs_changed'] = True
            elif path.startswith(('docs/', 'hub/')):
                result['docs_changed'] = True
                # Non-text contracts, scripts, configuration and unknown assets
                # must not silently skip application checks.
                if not path.endswith(('.md', *IMAGES)):
                    result['app_changed'] = True
            elif profile == 'template-cli' and path.endswith('.md'):
                result['docs_changed'] = True
            else:
                result['app_changed'] = True
        elif (path.endswith('.md') or path == 'tools/check_markdown_links.py'
              or (path.startswith('docs/') and path.endswith(IMAGES))):
            result['docs_changed'] = True
        else:
            result['app_changed'] = True
    return {**result, 'reason': 'diff', 'file_count': len(paths)}


def git(repo, *args):
    return subprocess.run(['git', *args], cwd=repo, check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60).stdout


def qualify(repo, profile, event, base, head):
    if profile not in PROFILES:
        raise ValueError('unknown profile')
    if event not in ('push', 'pull_request'):
        return full('manual_or_unknown_event')
    if (not SHA.fullmatch(base or '') or not SHA.fullmatch(head or '')
            or not base.strip('0') or not head.strip('0')):
        return full('missing_or_invalid_sha')
    try:
        # The comparison must describe the actual checkout tested by the workflow.
        if git(repo, 'rev-parse', 'HEAD').strip().decode('ascii') != head:
            return full('checkout_mismatch')
        git(repo, 'cat-file', '-e', base + '^{commit}')
        git(repo, 'cat-file', '-e', head + '^{commit}')
        # Divergence, force-push and unavailable ancestry are deliberately conservative.
        git(repo, 'merge-base', '--is-ancestor', base, head)
        raw = git(repo, 'diff', '--name-only', '-z', '--no-renames', '--no-ext-diff',
                  '--no-textconv', '--ignore-submodules=none', base, head, '--')
        paths = [os.fsdecode(p) for p in raw.split(b'\0') if p]
    except (OSError, ValueError, subprocess.SubprocessError):
        return full('git_comparison_failed')
    return classify(paths, profile)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path('.'))
    parser.add_argument('--profile', choices=PROFILES, required=True)
    parser.add_argument('--event', required=True)
    parser.add_argument('--base', default='')
    parser.add_argument('--head', default='')
    parser.add_argument('--github-output', type=Path)
    args = parser.parse_args()
    result = qualify(args.repo, args.profile, args.event, args.base, args.head)
    if args.github_output:
        with args.github_output.open('a', encoding='utf-8') as output:
            for key in FLAGS:
                output.write(f'{key}={str(result[key]).lower()}\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
