# Codewatch

**An open-source, explainable detector for AI-generated code.**
Built by the Data Science and Dev teams of the [Mozilla Campus Club of SLIIT](https://www.sliitmozilla.org/).

> **Signal, not verdict.** Codewatch gives a risk band (low / medium / high) and the specific
> signals behind it. A score is **never proof** that someone used AI or cheated. A human always
> makes the final call.

## Why this exists

AI-assisted coding is now the default. At events like Code Night, the real question is whether the
core logic was understood and built by the participant. Judges need a consistent, explainable
signal rather than gut instinct alone, and participants deserve transparent evaluation.
It is also a hands-on data science project for our members.

## v1 scope

| In scope | Out of scope (for now) |
|---|---|
| Python source code only | Other languages |
| Detection model + command-line tool | Web UI, hosting, automated pipelines |
| Input: a GitHub repo link or pasted code | Platform integration with event submissions |
| Output: risk band + top contributing features | Automatic flagging or punishment |
| Public datasets and self-generated samples only | Any private or past Code Night submissions |

## Roadmap

1. **Baseline (MVP):** stylometric features + simple classifier (logistic regression / random forest) on public data
2. **Perplexity:** add predictability scores from an open-source language model, run locally
3. **Domain-tune:** calibrate with consented real submissions, only once collected
4. **Advanced (stretch):** fine-tuned transformer classifier, only if simpler tiers hit a ceiling

See [docs/ROADMAP.md](docs/ROADMAP.md) for sprint-level detail.

## Quick start (for contributors)

```bash
git clone https://github.com/<your-username>/codewatch.git   # your fork
cd codewatch
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
codewatch --version
```

## Project layout

```
src/codewatch/
  features/   stylometric feature extractors
  models/     classifier training + inference
  scoring/    risk bands + explanations
  cli.py      command-line entry point
data/         scripts to fetch data (never the data itself)
notebooks/    exploration only
docs/         roadmap, scope, data and consent notes
tests/
```

## How to contribute

Anyone in the Data Science or Dev team can contribute.
Read [CONTRIBUTING.md](CONTRIBUTING.md), then pick an issue labelled
[`good-first-issue`](../../labels/good-first-issue) or [`help-wanted`](../../labels/help-wanted)
and comment on it to ask to be assigned.

## Limitations

Detectors make mistakes: false positives and false negatives are real. A model trained on one set of
AI generators may fail on another. Results must always be reviewed by a person.

## License

[MIT](LICENSE)
