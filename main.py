"""Deterministic one-line entry writer (standard library only, no network, no randomness).

Output: entry.txt, at most 159 chars.
"""
import os


ENTRY = "Food: 2/5, served late. Bed: my human's face. Staff: one nervous man who opens cans. Service: I screamed at 3am and he came running. Would not rebook."


MAX_CHARS = 159


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp.%d" % os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not written or not written.strip() or len(written) > MAX_CHARS or written != ENTRY:
        raise SystemExit("entry.txt failed read-back check")


if __name__ == "__main__":
    main()
