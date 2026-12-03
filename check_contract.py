"""Bounded source checks for the fictional fixture; does not run TypeScript or browsers."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


class Elements(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.items = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        self.items.append((tag, dict(attrs)))


def files():
    return {str(p.relative_to(ROOT)): p.read_text() for p in ROOT.rglob('*')
            if p.is_file() and p.suffix in ('.html', '.js', '.ts', '.json', '.yml')
            and not any(x in p.parts for x in ('node_modules', 'test-results', 'playwright-report', '.validation-tmp'))}


def issues(data):
    errors = set()
    for route in ('index', 'about', 'sign-in', 'contact'):
        text = data['demo-site/' + route + '.html']
        nodes = Elements(text).items
        if (sum(t == 'main' for t, _ in nodes) != 1
            or sum(t == 'h1' for t, _ in nodes) != 1
            or not any(t == 'html' and a.get('lang') == 'en' for t,a in nodes)):
            errors.add('page-semantics')
        for tag, attrs in nodes:
            if tag == 'a':
                href = attrs.get('href', '')
                if not href.startswith('#') and 'demo-site/' + (href.lstrip('/') or 'index.html') not in data:
                    errors.add('navigation-target')
    nodes = Elements(data['demo-site/contact.html']).items
    fields = [(t,a) for t,a in nodes if t in ('input', 'textarea')]
    labels = {a.get('for') for t,a in nodes if t == 'label'}
    if not fields or any('required' not in a or a.get('id') not in labels for _,a in fields):
        errors.add('form-contract')
    script = data['demo-site/demo.js']
    if 'contact.reset()' not in script or 'preventDefault()' not in script:
        errors.add('local-form-result')
    scan = data['tests/accessibility/a11y.spec.ts']
    if any(fragment not in scan for fragment in ("'target-size': { enabled: true }", "=== 'serious'", "=== 'critical'", '.toEqual([])')):
        errors.add('a11y-gate')
    config = data['playwright.config.ts']
    if 'forbidOnly: !!process.env.CI' not in config or any("...devices['Desktop " + device + "']" not in config for device in ('Chrome', 'Firefox', 'Safari')) or not re.search(r"import\s*\{[^}]*\bdevices\b[^}]*\}\s*from [\'\"]@playwright/test", config):
        errors.add('browser-config')
    workflow = data['.github/workflows/playwright.yml']
    refs = re.findall(r'uses:\s*(\S+)', workflow)
    if (not refs or any(not re.fullmatch(r'[\w.-]+/[\w./-]+@[0-9a-fA-F]{40}', r) for r in refs)
        or workflow.count('persist-credentials: false') != sum(r.startswith('actions/checkout@') for r in refs)
        or 'persist-credentials: true' in workflow or 'contents: read' not in workflow or 'contents: write' in workflow
        or 'npm test' not in workflow or 'working-directory:' in workflow):
        errors.add('workflow-contract')
    deps = json.loads(data['package.json'])['devDependencies']
    if any(not re.fullmatch(r'\d+\.\d+\.\d+', v) for v in deps.values()):
        errors.add('direct-dependency-pins')
    return errors


if __name__ == '__main__':
    errors = issues(files())
    print('Source contract: ' + (', '.join(sorted(errors)) if errors else 'PASS; browser behaviour remains unverified'))
    raise SystemExit(bool(errors))
