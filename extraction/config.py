# extraction/config.py
import argparse
from pathlib import Path

from .schema import ExtractionConfig


def parse_args(argv: list[str] | None = None) -> ExtractionConfig:
    p = argparse.ArgumentParser(
        description=(
            "Deterministically project a single Aviation_QA question by qas.id "
            "into an immutable derived artefact."
        )
    )

    p.add_argument("--dataset", required=True, help="Path to Aviation_QA dataset JSON.")
    p.add_argument(
        "--id",
        dest="qid",
        required=True,
        help="Question ID (qas.id) to project.",
    )
    p.add_argument("--out-dir", required=True, help="Directory for per-ID artefacts.")
    p.add_argument("--manifest", required=True, help="Path to append-only JSONL manifest.")
    p.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing artefact file for this ID.",
    )

    args = p.parse_args(argv)
    return ExtractionConfig(
        dataset_path=Path(args.dataset),
        output_dir=Path(args.out_dir),
        manifest_path=Path(args.manifest),
        question_id=args.qid,
        force=bool(args.force),
    )
