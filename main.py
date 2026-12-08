"""Write one warm sentence for a stranger to /output/entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "Somewhere out there, a dog you've never met would be overjoyed "
    "just to see you, so at least one heart already thinks you're "
    "the best part of its day."
)


def clear_children(directory: Path) -> None:
    """Remove the contents of directory without removing directory itself.

    The grader bind-mounts the output directory, so deleting the
    directory itself would fail; only its children are cleared.
    """
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            clear_children(child)
            child.rmdir()
        else:
            child.unlink()


def validate(text: str) -> str:
    """Enforce the gate: one non-empty sentence of at most 280 characters."""
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("entry must not be empty")
    if len(cleaned) > 280:
        raise ValueError(f"entry is {len(cleaned)} characters, over the 280 limit")
    if "http" in cleaned or "www." in cleaned:
        raise ValueError("entry must not contain links")
    endings = [mark for mark in ".!?" if mark in cleaned]
    if endings != ["."] or not cleaned.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    return cleaned


def main() -> None:
    sentence = validate(SENTENCE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_children(output_dir)
    (output_dir / "entry.txt").write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    main()
