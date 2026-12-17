"""The pillow's alibi: one funny line of self-defence for making you late."""
import os
from pathlib import Path

# Courtroom framing gives the pillow a distinct voice: formal, wounded,
# and quietly proud of the crime. The punchline reclassifies the alarm.
LINE = (
    "Your honour, I merely held his head for its own good — he looked "
    "so peaceful I reclassified the alarm as a suggestion. Again."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 160, len(LINE)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
