# data/

This folder holds **scripts that fetch or generate data**, never the data itself.
Everything in `data/` except this file is gitignored.

## Rules

- Do not commit datasets, generated samples, or trained models.
- Use public datasets (for example HC3) and self-generated samples only in v1.
- Human-written code must come from permissively licensed sources. Record source and license in
  [`docs/data-and-consent.md`](../docs/data-and-consent.md).
- Never add private or past Code Night submissions.

## Suggested layout (create as needed)

```
data/
  fetch_hc3.py          download and filter HC3
  generate_ai_code.py   generate AI code samples (record the generator + prompt set)
  collect_human_code.py collect permissively licensed human code
```
