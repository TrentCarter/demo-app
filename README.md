# Demo App

A sample project used as a **target repo** for testing Verdict's TicketOrchestrator, VSIX extension, and HMI features.

This repo is intentionally simple. Verdict's automation creates branches, PRs, and code changes here — NOT in the Verdict repo itself.

## Structure

```
src/
  app.py          - Main application
  utils.py        - Utility functions
tests/
  test_app.py     - Application tests
  test_utils.py   - Utility tests
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
```
