from __future__ import annotations

from prompt_change_audit.models import Rule

PROJECT_NAME = 'prompt-change-audit'
SUMMARY = 'Review prompt change logs for eval, owner, and rollback evidence.'
SAMPLE_RISK = 'changed system prompt eval missing owner unknown rollback none'
SAMPLE_CLEAN = 'changed system prompt eval run-42 owner ai-platform rollback previous_prompt_v3'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "endpoint", "service", "job", "route", "event")

RULES = (
    Rule(
        code='missing-eval',
        severity='high',
        pattern='\\beval\\s*(missing|none|null)\\b',
        message='prompt change lacks eval evidence',
        recommendation='Attach eval run or regression summary.',
    ),
    Rule(
        code='unknown-owner',
        severity='medium',
        pattern='\\bowner\\s*(unknown|none|null)\\b',
        message='prompt owner is missing',
        recommendation='Assign an owner for production prompt behavior.',
    ),
    Rule(
        code='missing-rollback',
        severity='low',
        pattern='\\brollback\\s*(none|missing|null)\\b',
        message='rollback path is missing',
        recommendation='Record previous prompt version or revert command.',
    ),
)
