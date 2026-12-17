"""Leave one short, polite note after a very bad day in production.

The program writes a single apologetic line to /output/entry.txt.
It uses only the Python standard library and exits successfully
once the note has been written.
"""

import os
from pathlib import Path


# One line, owning the mistake plainly, saying please, and offering
# to help put things right. The biscuits and visible hands are the
# comedy gap: a catastrophe answered with very small, earnest comforts.
MESSAGE = (
    "Terribly sorry, I deleted the production database. "
    "Please let me help restore the backup — I'll bring biscuits, "
    "keep my hands where you can see them, and touch nothing shiny."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")


def validate_message(message: str) -> str:
    """Return *message* stripped, after checking the entry gate.

    The gate is one UTF-8 line of 1-200 characters, so fail loudly
    here rather than writing an entry that would be rejected.
    """
    cleaned = message.strip()
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"message must be 1-200 characters, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("message must be a single line")
    return cleaned


def write_message(path: Path, message: str) -> None:
    """Write the validated *message* plus a newline to *path* as UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validate_message(message) + "\n", encoding="utf-8")


def output_path() -> Path:
    """Return the output path, honouring an OUTPUT override if set."""
    override = os.environ.get("OUTPUT")
    if override:
        return Path(override)
    return DEFAULT_OUTPUT


def main() -> int:
    """Write the entry note, falling back to a local folder if needed."""
    target = output_path()
    try:
        write_message(target, MESSAGE)
    except OSError:
        # If /output is not writable in this environment, keep the
        # entry available relative to the working directory instead.
        if target == FALLBACK_OUTPUT:
            raise
        write_message(FALLBACK_OUTPUT, MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
