"""The Router's Alibi -- entry program.

Writes one comedic line, spoken in the voice of a WiFi router
explaining why it dropped the connection at exactly the wrong moment,
to entry.txt in the output directory.

The line is written directly with open() and chmod 0o644 so the
grader (a different uid) can read it.
"""

import os

LINE = (
    "I cut you off mid 'I do.' "
    "The neighbour's microwave proposed first. "
    "I said yes. Your vows are still buffering."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
