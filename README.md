# Prompt Change Audit

> A small command-line review pass for prompt operations.

![Prompt Change Audit cover](assets/readme-cover.svg)

Review prompt change logs for eval, owner, and rollback evidence. The idea is simple: give Prompt Change Audit the local file or fixture, get a readable result, and decide what needs attention before the next handoff.

## Signals in plain English

- `missing-eval` (high): prompt change lacks eval evidence. Fix: Attach eval run or regression summary..
- `unknown-owner` (medium): prompt owner is missing. Fix: Assign an owner for production prompt behavior..
- `missing-rollback` (low): rollback path is missing. Fix: Record previous prompt version or revert command..

## Input and report

The reader accepts text, JSON, JSONL, or CSV. The default report is readable in a terminal or pull request; `--json` keeps the same findings available to automation.

## Demo

```bash
git clone https://github.com/mertefekurt/prompt-change-audit.git
cd prompt-change-audit
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
prompt-change-audit examples/sample.txt
prompt-change-audit examples/sample.txt --json
```

## Sanity checks

```bash
ruff check .
pytest
python -m prompt_change_audit --help
```
