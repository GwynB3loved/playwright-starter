# Dependency and action review

The Python code uses only the standard library; no third-party Python package
or upstream action implementation is bundled. The source-only JavaScript lab
examples are authored code, not vendored npm modules.

Active CI uses a full-SHA checkout reference. Playwright CI additionally uses
full-SHA setup and artifact actions. These are public upstream references,
not private-work hashes. Offline review checked their shape and read-only CI
permissions; upstream commit contents, availability, runtime support, dependency
licences and current advisories were not retrieved or independently verified.
The example workflow references are inert until a person adopts them.

Before adopting external packages or enabling hosted workflows, review their
actual distributed licence notices and upstream commits. No completed external
licence or vulnerability audit is claimed by this export.

Exact direct npm versions: `@playwright/test` 1.62.1, `playwright-core` 1.62.1
(pinned so the axe package's peer dependency resolves to the same version as the test runner),
`@axe-core/playwright` 4.10.2, `@types/node` 22.10.2 and `typescript` 5.9.3.
No implementation or lockfile was downloaded. Transitive versions and notices
remain unknown until the first approved resolution. Keep and review the generated
lockfile. The generated-lock artifact in CI records one run's resolution; it
cannot promise repeatability across dates. axe-core has its own MPL-2.0 terms;
no axe-core source is copied here.
