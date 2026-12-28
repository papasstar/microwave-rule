"""Save the office microwave rule as the entry output."""

from pathlib import Path


def main() -> None:
    entry_path = Path("/output/entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(
        "Please cover your lunch, dear colleague—the ceiling has tasted everyone's soup and would like to retire.",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
