# prompt-change-audit

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check prompt-change-audit`. This repository is archived.

Review prompt change logs for eval, owner, and rollback evidence.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `missing-eval` | high | Prompt change lacks eval evidence | Attach eval run or regression summary |
| `unknown-owner` | medium | Prompt owner is missing | Assign an owner for production prompt behavior |
| `missing-rollback` | low | Rollback path is missing | Record previous prompt version or revert command |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/prompt-change-audit.git
cd prompt-change-audit
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
changed system prompt eval missing owner unknown rollback none
```

```bash
prompt-change-audit examples/sample.txt
```

```text
# prompt-change-audit report

- risk level: **high**
- score: `9`
- records scanned: `1`

## Findings

- **high** `missing-eval` in `line:1`: prompt change lacks eval evidence
  - next: Attach eval run or regression summary.
- **medium** `unknown-owner` in `line:1`: prompt owner is missing
  - next: Assign an owner for production prompt behavior.
- **low** `missing-rollback` in `line:1`: rollback path is missing
  - next: Record previous prompt version or revert command.
```

A record that passes every check looks like this:

```text
changed system prompt eval run-42 owner ai-platform rollback previous_prompt_v3
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/prompt_change_audit/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
