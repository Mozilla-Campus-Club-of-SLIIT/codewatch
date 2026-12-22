# Contributing to Codewatch

Welcome. Codewatch is built by the Data Science and Dev teams of the Mozilla Campus Club of SLIIT.
Everyone from beginner to advanced is welcome. Please also read our [Code of Conduct](CODE_OF_CONDUCT.md).

## 1. Pick and claim an issue

1. Browse the [issues](../../issues). Filter by `good-first-issue` if you are new.
2. Comment on the issue: **"I'd like to take this."** A maintainer will assign it to you.
   Please do not start work on an issue assigned to someone else.
3. **Inactivity rule:** if an assigned issue has no activity for **7 days**, it may be reassigned.
   If you are stuck or busy, just say so on the issue. That is completely fine.
4. Not sure where to start? Ask in the `#codewatch` channel on Discord.

## 2. Set up your fork

```bash
# 1. Fork the repo on GitHub (button top-right), then:
git clone https://github.com/<your-username>/codewatch.git
cd codewatch

# 2. Add the original repo as "upstream"
git remote add upstream https://github.com/Mozilla-Campus-Club-of-SLIIT/codewatch.git

# 3. Create a virtual environment and install
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

# 4. Check everything works
pytest
```

## 3. Work on your issue

```bash
# Always start from the latest main
git checkout main
git pull upstream main

# Create a branch: feat/<issue-number>-short-name
git checkout -b feat/12-comment-density

# ... make your changes, add tests ...

ruff check .          # lint
pytest                # tests

git add .
git commit -m "Add comment density extractor (#12)"
git push origin feat/12-comment-density
```

Branch prefixes: `feat/` new work, `fix/` bug fixes, `docs/` documentation, `chore/` tooling.

## 4. Open a pull request

- Open the PR from your fork's branch against `main` of the main repo.
- Fill in the PR template and link the issue with `Closes #12`.
- Keep PRs small and focused: one issue per PR.
- At least **one maintainer review** is required before merging.
- Respond to review comments by pushing more commits to the same branch.

## 5. Project rules

### Code
- Python 3.10+. Format and lint with `ruff`.
- New feature extractors and scoring logic need **tests**. For model work, include the evaluation output or a sample result in the PR description.
- Use type hints and short docstrings on public functions.

### Data and licensing (important)
- **Never commit datasets, model files, or real submissions.** Data scripts only. See [data/README.md](data/README.md).
- Human-written code samples must come from **permissively licensed** sources. Record the source and license for each in [docs/data-and-consent.md](docs/data-and-consent.md).
- Do **not** use private or past Code Night submissions in v1.

### The "signal, not verdict" principle
Every score must come with its reasons. No code path may output a bare "AI" / "human" label, and nothing in the project should describe a score as proof of cheating.

## 6. Getting help

- Discord: `#codewatch`
- Comment on the issue and tag a maintainer
- Be kind. Questions are always welcome.
