# Prompt Change Audit

![Prompt Change Audit cover](assets/readme-cover.svg)

Review prompt change logs for eval, owner, and rollback evidence. It keeps the review small: one input file, a short list of findings, and enough context to fix the line that caused the warning.

## Checks in plain language

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `missing-eval` | high | prompt change lacks eval evidence | Attach eval run or regression summary. |
| `unknown-owner` | medium | prompt owner is missing | Assign an owner for production prompt behavior. |
| `missing-rollback` | low | rollback path is missing | Record previous prompt version or revert command. |

## Input contrast

```text
risky: changed system prompt eval missing owner unknown rollback none
clean: changed system prompt eval run-42 owner ai-platform rollback previous_prompt_v3
```

## Fresh clone path

```bash
git clone https://github.com/mertefekurt/prompt-change-audit.git
cd prompt-change-audit
python -m pip install -e ".[dev]"
prompt-change-audit examples/sample.txt
```

## How the check reads

![Workflow diagram](assets/readme-diagram.svg)
