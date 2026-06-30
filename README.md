# prompt-change-audit

**Spec Sheet.** Review prompt change logs for eval, owner, and rollback evidence.

## Purpose

Prompt changes are production changes. This CLI checks whether prompt edits include eval evidence and rollback notes.

## Supported Inputs

`prompt-change-audit` accepts prompt changelog, pull request text, or release note in text, JSON, JSONL, or CSV form.

## Options

```bash
python -m pip install -e ".[dev]"
prompt-change-audit examples/sample.txt
prompt-change-audit examples/sample.txt --json --fail-on medium
```

## Example Finding

| Rule | Severity | Meaning |
|---|---:|---|
| `missing-eval` | high | prompt change lacks eval evidence |
| `unknown-owner` | medium | prompt owner is missing |
| `missing-rollback` | low | rollback path is missing |

## Contributing

```bash
ruff check .
pytest
python -m prompt_change_audit --help
```

License: MIT

### Example Input

```text
changed system prompt eval missing owner unknown rollback none
```

### Architecture

`cli.py` reads files, `core.py` evaluates records, and `rules.py` keeps the prompt-change-audit policy surface explicit.
