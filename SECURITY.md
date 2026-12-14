# Security

This repository holds the record of a study: scripts, small test apps and the output of their
runs. Read the scripts before running them. They change the machine they run on:

- Each run of mobile-agent-testers first shuts down every running Android emulator, then starts
  the `devdrop_api35` emulator with its data wiped.
- `build.py` makes a new signing key, with the password `devdrop`, in a new temporary folder each
  time it runs, and leaves that folder in place. The key signs the test apps only.
- mobile-agent-testers' own script runs Claude Code as an agent. Its allowlist lets the agent run
  `adb` with any arguments, its two helper scripts, `sleep`, `ls` and `mkdir`, read its brief and
  results, and write only under `results/`. `adb` reaches every attached Android device, so detach
  physical phones before running it. What the agent reads, including screenshots of the
  emulator, is sent to the model provider.

The published files were checked for local paths, account details and credentials, and a test
keeps them out. See [Method](docs/method.md) for what was left out.

## Reporting a vulnerability

Please report security problems privately, through GitHub's "Report a vulnerability" button on the
repository's Security tab. Please do not open a public issue. You can expect a reply within a week.
Problems in devdrop or mobile-agent-testers belong in those projects.
