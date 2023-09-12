"""Helper to bake a small write-up from recent HorizonScout prompts."""
from pathlib import Path
from datetime import date

from horizon_scout.core import PromptAgenda

DIGEST_PATH = Path("notes/weekly_digest.md")


def build_digest(seed: int | None = None, count: int = 3) -> str:
    agenda = PromptAgenda(seed=seed)
    lines = [f"# Weekly digest {date.today()}\n"]

    for _ in range(count):
        prompt = agenda.next_prompt()
        lines.append("* " + agenda.quick_note())

    return "\n".join(lines) + "\n"


def write_digest(path: Path | None = None) -> None:
    buffer = build_digest()
    (path or DIGEST_PATH).write_text(buffer)


if __name__ == "__main__":
    try:
        write_digest()
    except Exception as exc:  # pragma: no cover
        print("Failed to write digest", exc)
