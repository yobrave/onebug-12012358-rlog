import json
import os

SLUG = "u-mgwals-release-notes-from-real-life-d5b2f040"
MAX_CHARS = 160
REVISION = "rlog-12012358"
REPORT_KEYS = ("slug", "chars", "limit", "staged", "revision")


def read_note():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "entry.txt"), "rb") as fh:
        blob = fh.read().decode("utf-8")
    lines = [ln.strip() for ln in blob.splitlines() if ln.strip()]
    note = lines[0] if lines else ""
    return note, len("".join(blob.split()))


def publish(report, note):
    out_root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_root, exist_ok=True)
    path = os.path.join(out_root, "entry.txt")
    if report["staged"]:
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(note + "\n")
    print(json.dumps({k: report[k] for k in REPORT_KEYS}))


def main():
    note, char_count = read_note()
    publish(
        {
            "slug": SLUG,
            "chars": char_count,
            "limit": MAX_CHARS,
            "staged": 0 < char_count <= MAX_CHARS,
            "revision": REVISION,
        },
        note,
    )


if __name__ == "__main__":
    main()
