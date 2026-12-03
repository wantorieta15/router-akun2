# REVISER (tahap 2, sesi 7722c6d5-8281-469a-bba2-0fb7984e6f6e):
# Rewrite struktural dari entri builder (sesi 7e56d51a-b013-4a99-aa00-859d211eba82).
# Teks entri TIDAK DIUBAH sama sekali -- LINE di bawah ini byte-identik
# dengan versi builder (test-run sha256 entry.txt harus tetap
# c56b1e56e3466e08b6bd76bfad38f00a73fc5bed04446c9166e7a816310a6e01).
# Yang berubah hanya struktur: logika tulis dipindah ke class
# RouterAlibiEntry + helper module-level, supaya alur output
# (resolve dir -> path -> tulis -> chmod 0o644) eksplisit dan teruji.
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


def build_entry_text():
    """Return the exact entry line (unchanged from the builder version)."""
    return LINE


def entry_char_count():
    """Length of the entry line, for a quick sanity check (110 chars)."""
    return len(build_entry_text())


class RouterAlibiEntry:
    """Owns resolving the output path and writing entry.txt."""

    def __init__(self, out_dir=None):
        self.out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    @staticmethod
    def validate(text):
        """Guard: the entry must be one non-empty line before writing."""
        if not text or "\n" in text.strip():
            raise ValueError("entry must be a single non-empty line")
        return text

    def entry_path(self):
        os.makedirs(self.out_dir, exist_ok=True)
        return os.path.join(self.out_dir, "entry.txt")

    def write(self):
        path = self.entry_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.validate(build_entry_text()))
        os.chmod(path, 0o644)
        return path


def main():
    RouterAlibiEntry().write()


if __name__ == "__main__":
    main()
