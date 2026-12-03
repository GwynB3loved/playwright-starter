# Reproduce the Python checks

Requires Python 3.10+ and its standard library. There are no packages to install.
From this repository:

```sh
python3 validate.py
```

Expected: `PASS: ... serial checks; receipt written.` Exit 0 indicates success;
exit 1 means a failed check or empty discovery. A failed check stops later checks.
`verification.json` records the exact commands, output and exit status, and is
ignored by version control. Each check runs in its own process using the current
Python interpreter. Temporary files use `TMPDIR` when set. The existing per-child
timeout is 600 seconds.

The runner does not query system memory or require a platform status file, Bash,
GNU utilities or a minimum amount of free RAM. Portability regressions simulate
both a platform without that status file and a machine with limited free RAM.
Named source mutations prove those regressions detect accidental host preflights.
This is not a claim that every platform has been exercised.

No browser, workflow, action or fixture shell code executes through this runner.
The active CI uses this Python command, read-only repository permissions and
checkout without persisted credentials. Remote actions use full commit SHAs;
upstream availability and actual hosted execution still need review.
