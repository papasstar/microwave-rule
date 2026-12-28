"""Write the polite office-microwave rule to the entry file."""
from pathlib import Path

RULE = (
    "Please cover your lunch, dear colleague—the ceiling has tasted "
    "everyone's soup and would like to retire."
)

if __name__ == "__main__":
    outfile = Path("/output/entry.txt")
    outfile.parent.mkdir(parents=True, exist_ok=True)
    outfile.write_text(RULE, encoding="utf-8")
