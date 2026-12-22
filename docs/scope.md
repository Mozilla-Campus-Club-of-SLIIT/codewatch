# v1 Scope

## Decisions

| Topic | Decision |
|---|---|
| Language | Python only (simplest to start; widest public data availability) |
| Training data | Public datasets and self-generated samples only |
| Past Code Night code | Not used |
| Input | GitHub repo URL or pasted/file code |
| Output | Risk band (low / medium / high) + top contributing features |
| Interface | Command-line tool |
| Who can contribute | Data Science and Dev teams (self-assign via issue comments) |

## Risk bands

| Band | Meaning |
|---|---|
| Low | Patterns consistent with human-authored work |
| Medium | Some AI-consistent signals; worth a quick look |
| High | Multiple strong signals; flagged for human review |

Nothing is ever auto-flagged as cheating. A human decides.

## Out of scope

Other languages, web UI, hosting, automation, platform integration, judge-agreement metrics (a v2 goal once labelled ground truth exists).
