from pathlib import Path

ENTRY = (
    "v4.1.2 fridge patch: mystery container auto-promotes to science "
    "experiment after 30 days unopened. Won't fix — it's load-bearing."
)


def emit() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    emit()
