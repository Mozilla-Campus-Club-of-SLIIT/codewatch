"""Fetch and filter the HC3 (Human ChatGPT Comparison Corpus) dataset.

Downloads public human-vs-AI text pairs from Hugging Face (``Hello-SimpleAI/HC3``)
and writes a normalized, filtered JSONL file to ``data/raw/hc3_filtered.jsonl``
(which is gitignored).

Filtering choices
-----------------
- **Subset**: Defaults to ``all`` (all HC3 domains). Override with ``--subset``.
- **Non-empty text**: Drops empty or whitespace-only answers.
- **Minimum length**: Keeps answers with at least ``--min-chars`` characters
  (default: 50) to remove trivial fragments and one-word responses.
- **Deduplication**: Removes duplicate ``(label, text)`` entries after stripping
  leading/trailing whitespace.
- **Class cap (optional)**: ``--max-per-class`` limits the number of saved human
  and AI samples separately (default: no cap).

Dataset source & license
------------------------
- Source: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- License: CC-BY-SA-4.0 (source subsets with stricter licenses retain their own
  terms). See ``docs/data-and-consent.md`` for details.

Usage
-----
    python data/fetch_hc3.py
    python data/fetch_hc3.py --subset wiki_csai --min-chars 80 --max-per-class 500
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any

DATASET_ID = "Hello-SimpleAI/HC3"
DEFAULT_SUBSET = "all"
DEFAULT_MIN_CHARS = 50
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "raw" / "hc3_filtered.jsonl"
HF_JSONL_URL = (
    "https://huggingface.co/datasets/Hello-SimpleAI/HC3/resolve/main/{subset}.jsonl"
)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Download and filter the HC3 dataset into data/raw/.",
    )
    parser.add_argument(
        "--subset",
        default=DEFAULT_SUBSET,
        help="HC3 subset name (e.g. all, open_qa, reddit_eli5, wiki_csai). Default: all.",
    )
    parser.add_argument(
        "--min-chars",
        type=int,
        default=DEFAULT_MIN_CHARS,
        help=f"Minimum character length for kept answers. Default: {DEFAULT_MIN_CHARS}.",
    )
    parser.add_argument(
        "--max-per-class",
        type=int,
        default=None,
        help="Optional maximum number of samples to keep per class (human / ai).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output JSONL file path. Default: {DEFAULT_OUTPUT}.",
    )
    return parser.parse_args()


def load_hc3_rows(subset: str) -> Iterable[dict[str, Any]]:
    """Load the HC3 dataset split from Hugging Face.

    Tries the standard dataset loader first. On ``datasets >= 3.x`` (where
    legacy script loaders like ``HC3.py`` are disabled), falls back to reading
    the raw JSONL file directly from the Hugging Face repository.
    """
    try:
        from datasets import load_dataset
    except ImportError as exc:
        raise SystemExit(
            "The 'datasets' package is required. Install it with: pip install datasets"
        ) from exc

    try:
        ds = load_dataset(DATASET_ID, subset, split="train")
    except Exception:
        data_url = HF_JSONL_URL.format(subset=subset)
        print(f"Falling back to direct JSONL download: {data_url}")
        ds = load_dataset("json", data_files=data_url, split="train")
    return ds


def build_filtered_samples(
    rows: Iterable[dict[str, Any]],
    *,
    min_chars: int,
    max_per_class: int | None,
) -> tuple[list[dict[str, str]], dict[str, int]]:
    """Flatten HC3 rows into labeled human/AI samples and apply filters."""
    samples: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    stats = {
        "raw_rows": 0,
        "human": 0,
        "ai": 0,
        "skipped_empty_or_short": 0,
        "skipped_duplicate": 0,
    }

    for row in rows:
        stats["raw_rows"] += 1
        question = str(row.get("question") or "").strip()
        source = str(row.get("source") or "hc3").strip()

        label_groups = (
            ("human", row.get("human_answers") or []),
            ("ai", row.get("chatgpt_answers") or []),
        )
        for label, answers in label_groups:
            if max_per_class is not None and stats[label] >= max_per_class:
                continue
            for raw_answer in answers:
                if max_per_class is not None and stats[label] >= max_per_class:
                    break
                text = str(raw_answer or "").strip()
                if len(text) < min_chars:
                    stats["skipped_empty_or_short"] += 1
                    continue
                key = (label, text)
                if key in seen:
                    stats["skipped_duplicate"] += 1
                    continue
                seen.add(key)
                samples.append(
                    {
                        "label": label,
                        "source": source,
                        "question": question,
                        "text": text,
                    }
                )
                stats[label] += 1

    return samples, stats


def write_jsonl(samples: Iterable[dict[str, str]], output_path: Path) -> None:
    """Write samples to a UTF-8 JSONL file, creating parent directories."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as fh:
        for sample in samples:
            fh.write(json.dumps(sample, ensure_ascii=False) + "\n")


def main() -> None:
    """Entry point for downloading, filtering, and saving HC3."""
    args = parse_args()
    print(f"Loading {DATASET_ID} (subset={args.subset!r})...")
    rows = load_hc3_rows(args.subset)

    samples, stats = build_filtered_samples(
        rows,
        min_chars=args.min_chars,
        max_per_class=args.max_per_class,
    )
    write_jsonl(samples, args.output)

    print(f"Saved filtered dataset to: {args.output}")
    print(f"Raw rows processed:        {stats['raw_rows']}")
    print(f"Human samples:             {stats['human']}")
    print(f"AI samples:                {stats['ai']}")
    print(f"Total samples saved:       {stats['human'] + stats['ai']}")
    print(f"Skipped (empty/short):     {stats['skipped_empty_or_short']}")
    print(f"Skipped (duplicates):      {stats['skipped_duplicate']}")


if __name__ == "__main__":
    main()
