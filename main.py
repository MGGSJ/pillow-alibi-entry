"""Pillow alibi entry: the pillow testifies in its own defence.

The harness reads one English line (160 characters at most) from
/output/entry.txt, so this program puts the pillow's statement there.
"""
from pathlib import Path

TESTIMONY = (
    "I held his head hostage for warmth, Your Honor; "
    "the alarm clock started it by screaming before sunrise."
)


def check_statement(text: str) -> str:
    """Return the statement once it fits the competition gate."""
    if not 1 <= len(text) <= 160:
        raise ValueError("statement must be 1-160 characters")
    if text != text.strip() or "\n" in text:
        raise ValueError("statement must be a single trimmed line")
    if "http" in text or "www." in text:
        raise ValueError("the pillow does not cite links in court")
    return text


def deliver(text: str) -> Path:
    """Write to /output when the sandbox allows it, else ./output."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output folder")


if __name__ == "__main__":
    deliver(check_statement(TESTIMONY))
