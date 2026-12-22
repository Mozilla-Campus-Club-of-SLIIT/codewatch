# Roadmap

Two-week sprints. MVP first, scale later.

## Phase 1: Baseline (MVP)  [Sprints 1-2]

Stylometric features + a simple, interpretable classifier on public data.

**Sprint 1 exit criteria**
- [ ] Data pipeline reproducibly pulls HC3 and self-generated code
- [ ] At least 5 stylometric features extracted, with tests
- [ ] Baseline classifier trained, with an evaluation report
- [ ] CLI outputs a risk band plus top reasons for a sample input
- [ ] Limitations documented honestly (false positives, public-data-only accuracy)

**Sprint 2**
- Test the MVP on varied generators and held-out samples; tune
- Finalize scoring and explanation output

## Phase 2: Perplexity  [Sprint 3, stretch]

Add predictability scores from an open-source language model (for example GPT-2), run locally. No API cost.

## Phase 3: Domain-tune

Calibrate using real, consented Code Night submissions once collected. Never used for punitive scoring.

## Phase 4: Advanced (stretch)

Fine-tuned transformer classifier, only if simpler tiers hit a ceiling.

## Out of scope for v1

Other languages, web UI, hosting, automated submission pipeline.
