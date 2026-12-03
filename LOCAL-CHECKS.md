# Recorded local checks — 0.1.0

Recorded on 2026-11-16 from this repository's own root. The serial review harness
executed every command enumerated by `validate.commands()` with its expected exit.

- 22 Python unittest cases passed, including 18 named changed-input or
  failure-handling mutant cases.
- 5 source-mutation probes were killed; 0 CLI/builder checks returned their
  expected exits. Source probes pass only when the deliberately broken behaviour
  is rejected by its named check.
- Total: 27 serial checks; no failed or unrun checks.

Run `python3 validate.py` to reproduce the same check plan and create a machine-local
`verification.json`. It requires no system-memory preflight or platform status file.
See VALIDATION.md for the receipt and README for the scope and limitations.
No browser, hosted workflow, cloud operation or assistive-technology session
is established by these Python results.

These are source checks only. No npm resolution, TypeScript compilation, browser,
axe run, or visual baseline was executed. Device-preset mutants check that all
three configured projects retain the Playwright desktop preset settings.

## Browser run: 18 Nov 2026

One local run on Linux with Node 24.22.3 and the pinned packages (`@playwright/test` and
`playwright-core` 1.62.1), each step under a timeout and a memory limit:

- `npm install --ignore-scripts`: 9 packages; `playwright-core` resolves once (deduplicated).
- `npm run typecheck`: no errors.
- `python3 validate.py`: PASS, 27 serial checks.
- `npx playwright test --project=chromium`: 9 passed, 1 skipped (the opt-in visual test).
- `npx playwright test --project=firefox`: 9 passed, 1 skipped (the opt-in visual test).
- `RUN_VISUAL=1`, Chromium: a baseline was generated, then the next run matched it. The
  baseline is machine-local and is not committed.
- WebKit: not run. This machine lacks two system libraries WebKit needs. The CI workflow
  installs browser dependencies with `--with-deps`.

Two fixes came out of this run: `reducedMotion` now sits under `contextOptions` (the config
did not type-check), and `playwright-core` is pinned so the axe package's peer dependency
resolves to the runner's version instead of a newer one.
