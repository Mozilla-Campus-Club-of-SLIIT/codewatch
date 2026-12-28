# Data and Consent

## Principles

1. Public data first. Only public datasets and self-generated samples in v1.
2. Permissive licenses only for human-written code.
3. Real submissions are private. They never enter this repository.
4. Scores are signals, never used for punitive decisions in v1.

## Source register

Add one row per data source you use.

| Source | Type (human / AI) | License | Link | Added by | Notes |
|---|---|---|---|---|---|
| HC3 | Human & AI text (comparison corpus) | CC-BY-SA-4.0 (stricter source subset licenses apply) | https://huggingface.co/datasets/Hello-SimpleAI/HC3 | @Chathuka-Pehesara | Fetched via `data/fetch_hc3.py` into gitignored `data/raw/hc3_filtered.jsonl`; used for general AI-vs-human patterns |
| Self-generated | AI code | n/a (record generator + prompt set) | | | |

## Future: consent for real submissions (Phase 3)

Registration for events should include an opt-in line, for example: *"Submissions may be analyzed
for an internal originality-signal research project."* Real submissions are stored privately,
used only for calibration, and are never published or used for punitive scoring.
