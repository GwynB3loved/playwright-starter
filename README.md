# playwright-starter

A TypeScript Playwright starter with page objects, accessibility smoke checks and
CI, using the fictional Paper Kite site. Version 0.1.0.

## What it shows

- Five smoke cases: home, navigation, a display-name stub, successful contact
  submission and rejection of empty required fields.
- Four route accessibility cases using axe-core's default rules plus the
  explicitly enabled WCAG 2.2 target-size rule. Serious and critical findings
  block a run; lower-impact findings still need review.
- Chromium, Firefox and WebKit projects, isolated page-object fixtures, HTML and
  JUnit reports, failure screenshots and retry traces.
- A separate optional visual case, skipped until a person approves baselines.

## Quick start

For the offline Python source checks, with Python 3.10+ on Linux:

```sh
python3 validate.py
```

For browser execution on a development machine with Node 22, npm, Python 3 and
Playwright-compatible OS libraries, a person runs:

```sh
npm install --ignore-scripts --no-audit --no-fund
npx --no-install playwright install chromium firefox webkit
npm run typecheck
npm test
```

These browser commands install dependencies and start a demo server. They have
not been executed for this export. There is no supplied dependency lock: direct
versions are exact, but transitive resolution is not frozen. Review and retain
the generated `package-lock.json`; subsequent installs can use `npm ci`.
CI currently resolves dependencies and uploads the resulting lock with reports.
This avoids a workflow that depends on an absent lockfile, but repeatability
across dependency-resolution dates remains an explicit limit.

Run `npm run test:smoke`, `npm run test:a11y`, or `npm run report` for subsets or
the HTML report. Default reports are `playwright-report/index.html` and
`test-results/junit.xml`. Only fictional inputs belong in captured evidence.
The default suite defines 27 browser cases and three optional skips across the
three projects; these are source-derived expectations, not observed passes.

### Adapt to another site

Leave `BASE_URL` unset for the demo. Setting it disables the demo server;
`.env.example` is documentation and is not automatically loaded. For an approved
test environment, export `BASE_URL` and adapt routes, locators and assertions in
`pages/` and `tests/`. A fictional configuration example is:

```sh
BASE_URL=https://staging.example.test npm run test:smoke
```

No authentication is implemented. Replace the display-name stub with an approved
authentication fixture before claiming sign-in coverage. Keep real credentials
out of fixtures and logs.

## Layout and tests

`pages/` holds page objects; `fixtures/test.ts` provides isolated objects;
`tests/` contains smoke, accessibility and optional visual specs; `demo-site/`
is the fictional target. `check_contract.py` and `test_contract.py` perform bounded
Python source checks with named changed-input mutants. See [VALIDATION.md](VALIDATION.md)
for runner details and [BEHAVIOURAL-MUTANTS.md](BEHAVIOURAL-MUTANTS.md) for the
browser mutation catalogue. Browser mutants have not run.

For optional visual baselines, use a fixed platform, run
`RUN_VISUAL=1 npm run test:visual -- --update-snapshots`, review the generated image,
then compare with `RUN_VISUAL=1 npm run test:visual`. Do not approve unexpected drift.

## Honest limits

Python checks do not compile TypeScript, resolve npm packages or execute a browser.
A local run on 18 Nov 2026 (Linux, Node 24, Playwright 1.62.1) passed type checking and
the smoke and axe tests in Chromium and Firefox; the opt-in visual test matched its own
fresh baseline on a second run. WebKit was not run locally. See LOCAL-CHECKS.md.
A passing automated accessibility scan cannot establish WCAG conformance: keyboard,
screen-reader, reflow and content checks require human evaluation. The site has no
real accounts or message delivery. CI is configured but no hosted run is claimed.

## How this was built

I designed and scoped it, and decided what counts as done. AI coding agents did much of the building, and a separate reviewer checked the work. Nothing above counts until a test run or my own check shows it.

## Licence

MIT. See [LICENSE](LICENSE). External packages and actions retain their own licences;
no external dependency implementation is bundled.

Local verification: **22 Python tests passed** (18 named mutant cases),
plus 5 source probes and 0 CLI/builder checks.
See [LOCAL-CHECKS.md](LOCAL-CHECKS.md) for the recorded scope and
[DEPENDENCIES.md](DEPENDENCIES.md) for external-review limits.
