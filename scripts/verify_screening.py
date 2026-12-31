"""Offline screening verification using the installed trusted snapshots."""
import argparse
from pathlib import Path

from dss.screening_export import replay_screening


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        record = replay_screening(args.file.read_bytes())
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")
    print("Screening verified by exact recomputation.", record["judgement"]["approval_status"])


if __name__ == "__main__":
    main()
