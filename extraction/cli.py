# extraction/cli.py
from typing import List, Optional

from .config import parse_args
from .engine import run_extraction


def main(argv: Optional[List[str]] = None) -> None:
    cfg = parse_args(argv)
    run_extraction(cfg)


if __name__ == "__main__":
    main()
