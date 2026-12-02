import json
import os
from pathlib import Path

checks = []
notes_cap = 160

def load_note():
    here = Path(__file__).resolve().parent
    return (here / "entry.txt").read_text(encoding="utf-8").strip()

def emit(note):
    where = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    where.mkdir(parents=True, exist_ok=True)
    target = where / "entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(note + "\n")

note = load_note()
checks.append(("nonempty", bool(note)))
checks.append(("within_cap", len(note) <= notes_cap))
if not all(ok for _, ok in checks):
    raise SystemExit("release note failed: " + repr(checks))
emit(note)
print(json.dumps({"ok": True, "release": "v2.3.1", "tag": "rlog-r2-1202", "notes_len": len(note), "budget": notes_cap}))
