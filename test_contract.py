"""Fictional source regressions and one named changed-input mutant per source rule."""
import unittest
import check_contract as checker

MUTANTS = {
    'page-semantics': ('demo-site/index.html', '<main', '<section'),
    'navigation-target': ('demo-site/index.html', 'about.html', 'missing.html'),
    'form-contract': ('demo-site/contact.html', ' required', ''),
    'local-form-result': ('demo-site/demo.js', 'contact.reset()', 'void 0'),
    'a11y-gate': ('tests/accessibility/a11y.spec.ts', "=== 'critical'", "=== 'minor'"),
    'browser-config': ('playwright.config.ts', 'forbidOnly: !!process.env.CI', 'forbidOnly: false'),
    'workflow-contract': ('.github/workflows/playwright.yml', 'persist-credentials: false', 'persist-credentials: true'),
    'direct-dependency-pins': ('package.json', '"1.62.1"', '"^1.62.1"'),
}


class SourceContract(unittest.TestCase):
    def test_fictional_source_contract(self):
        self.assertEqual(set(), checker.issues(checker.files()))


def add_mutant(rule, mutation):
    def case(self):
        data = checker.files()
        path, original, replacement = mutation
        self.assertIn(original, data[path])
        data[path] = data[path].replace(original, replacement, 1)
        self.assertIn(rule, checker.issues(data))
    setattr(SourceContract, 'test_mutant_' + rule.replace('-', '_'), case)


for rule, mutation in MUTANTS.items():
    add_mutant(rule, mutation)


class WorkflowDefects(unittest.TestCase):
    def assert_rejected(self, old, new):
        data = checker.files()
        path = '.github/workflows/playwright.yml'
        self.assertIn(old,data[path])
        data[path] = data[path].replace(old,new,1)
        self.assertIn('workflow-contract',checker.issues(data))
    def test_mutant_mutable_action_ref(self):
        self.assert_rejected('11bd71901bbe5b1630ceea73d27597364c9af683','v4')
    def test_mutant_write_permission(self):
        self.assert_rejected('contents: read','contents: write')
    def test_mutant_missing_browser_command(self):
        self.assert_rejected('run: npm test','run: echo omitted')
    def test_mutant_nested_repository_path(self):
        self.assert_rejected('    runs-on: ubuntu-24.04','    runs-on: ubuntu-24.04\n    working-directory: wrong')


class DevicePresetMutants(unittest.TestCase):
    def assert_missing_preset_rejected(self, device, browser):
        data = checker.files()
        preset = "...devices['Desktop " + device + "']"
        self.assertIn(preset, data['playwright.config.ts'])
        data['playwright.config.ts'] = data['playwright.config.ts'].replace(
            preset, "browserName: '" + browser + "', viewport: { width: 1280, height: 720 }", 1)
        self.assertIn('browser-config', checker.issues(data))

    def test_mutant_chrome_preset_replaced_by_viewport(self):
        self.assert_missing_preset_rejected('Chrome', 'chromium')

    def test_mutant_firefox_preset_replaced_by_viewport(self):
        self.assert_missing_preset_rejected('Firefox', 'firefox')

    def test_mutant_safari_preset_replaced_by_viewport(self):
        self.assert_missing_preset_rejected('Safari', 'webkit')

    def test_mutant_device_import_removed(self):
        data = checker.files()
        data['playwright.config.ts'] = data['playwright.config.ts'].replace('defineConfig, devices', 'defineConfig')
        self.assertIn('browser-config', checker.issues(data))
