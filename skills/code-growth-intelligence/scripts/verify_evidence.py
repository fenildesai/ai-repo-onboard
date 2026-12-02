"""Verify that quoted text occurs at the cited repository-relative lines."""
import argparse
import json
from pathlib import Path


def verify(root, evidence):
    if not isinstance(evidence, list) or not evidence:
        raise ValueError("Evidence must be a nonempty JSON array")
    for index, item in enumerate(evidence, 1):
        try:
            if not isinstance(item, dict):
                raise ValueError("Expected an object")
            path = Path(item["path"])
            start, end, quote = item["start"], item["end"], item["quote"]
            if path.anchor or ".." in path.parts:
                raise ValueError("Expected a repo-relative path without traversal")
            if type(start) is not int or type(end) is not int or not 1 <= start <= end:
                raise ValueError("Expected positive inclusive line numbers")
            if not isinstance(quote, str) or not quote.strip():
                raise ValueError("Expected a nonempty quote")
            source = (root / path).resolve()
            if not source.is_relative_to(root) or not source.is_file():
                raise ValueError("Expected a file inside the repository")
            lines = source.read_text(encoding="utf-8-sig").splitlines()
            normalized = quote.replace("\r\n", "\n").replace("\r", "\n")
            if end > len(lines) or normalized not in "\n".join(lines[start - 1:end]):
                raise ValueError("Quote mismatch or line range outside file")
        except (KeyError, OSError, RuntimeError, TypeError, ValueError) as error:
            yield f"Evidence {index}: {error}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("evidence", type=Path)
    args = parser.parse_args()
    root = args.repository.resolve()
    try:
        if not root.is_dir():
            raise ValueError("Repository must be a directory")
        evidence = json.loads(args.evidence.read_text(encoding="utf-8-sig"))
        errors = list(verify(root, evidence))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print(f"Verified {len(evidence)} evidence spans")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
