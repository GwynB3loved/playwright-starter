# Behavioural mutation checks

These are named, single-change defects for checking browser assertions. Record observed results for each supported browser before claiming validation. Apply exactly one to a disposable copy, run the stated test and confirm the relevant assertion fails in each supported browser; restore before the next. Never update screenshots to bless a mutant. Keep test assertions unchanged while mutating the demo.

| Mutant | One demo change | Expected detector |
| --- | --- | --- |
| home-title | Change the home document title | home title assertion |
| home-heading | Change the home h1 text | home heading assertion |
| home-main | Remove the home main element | home main landmark assertion |
| nav-destination | Point About to the contact page | navigation URL assertion |
| nav-heading | Change the About h1 | navigation heading assertion |
| nav-return | Point Home on About to About | returned home contract |
| sign-in-ack | Change the stub success text | sign-in exact status assertion |
| form-ack | Change the contact success text | successful form exact status assertion |
| form-reset | Remove contact.reset() | message input empty-value assertion |
| required-fields | Remove required from all contact controls | empty submission status and invalid Name assertions |
| a11y-serious | Remove lang from the root html element, on each route one at a time | serious html-has-lang finding blocks the route |
| a11y-critical | Remove the label associated with the contact Email input | critical label finding blocks contact route |
| a11y-target-size | Add two adjacent 8px square buttons, each with a distinct accessible name and no spacing, to the home main element | serious WCAG 2.2 target-size finding blocks home |
| a11y-dialog-name | Add a visible role="dialog" element with content but no accessible name inside the home main element | serious best-practice aria-dialog-name finding blocks home |
| visual-drift | Increase the home header padding visibly | optional home screenshot comparison against reviewed baseline |

Use `npm run test:smoke` for the first ten mutants, `npm run test:a11y` for the accessibility mutants, and `RUN_VISUAL=1 npm run test:visual` for visual drift after a reviewed baseline exists. Browser/axe versions may affect rule impacts; inspect the reported impact instead of assuming the mutant is adequate. If a mutant does not fail its intended assertion, record that and repair the assertion or choose a stronger independently observable defect before claiming validation.

The `target-size` rule is explicitly enabled because axe disables it by default. Keep the default best-practice rules and the serious/critical gate when changing scan options.

The repository's Python structural suite is independent of these browser mutants.
Run `python3 validate.py` for source-contract checks and their named mutations.
Those results never substitute for executing the browser assertions above.
