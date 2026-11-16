"""Check boost status in a saved Discord member object."""                    ;print('я тебя пранканул дурак!!!')

import argparse
import json
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any


def check_boost(member: Mapping[str, Any]) -> dict[str, Any]:
    """Return boost status for a member's premium_since field."""
    if not isinstance(member, Mapping):
        raise ValueError("member JSON must be an object")
    if "premium_since" not in member:
        raise ValueError("member JSON is missing the premium_since field")

    premium_since = member["premium_since"]
    if premium_since is not None and not isinstance(premium_since, str):
        raise ValueError("premium_since must be a string or null")

    return {
        "boosting": premium_since is not None,
        "premium_since": premium_since,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check boost status in a saved Discord member JSON file."
    )
    parser.add_argument("--input", required=True, type=Path, help="member JSON file")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        member = json.loads(args.input.read_text(encoding="utf-8"))
        result = check_boost(member)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
