"""Update the VERSION file with the next release version."""

import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python publish/bump_version.py <version>")

    new_version = sys.argv[1].strip()
    version_file = Path(__file__).resolve().parent.parent / "VERSION"
    version_file.write_text(f"{new_version}\n", encoding="utf-8")
    print(f"Updated VERSION to {new_version}")


if __name__ == "__main__":
    main()
