"""He Took the Stairs Right in Front of Me.

Entry for make.fun's "The Funniest One-Line Excuse Your Elevator Gave for
Stopping Between Floors" bounty. The elevator explains itself in first
person, in exactly one line of 103 characters, and writes that line as
UTF-8 to /output/entry.txt with mode 0644. The grudge is specific: a
passenger from accounting who took the stairs last Tuesday, right in
front of the elevator, and now expects a ride. The winning line came
from a head-to-head candidate duel between the assistant and GPT+;
winning source: GPT+. Standard library only, fully deterministic.
"""

import os

TEXT = "I stopped because the guy from accounting got in. Last Tuesday he took the stairs right in front of me."


def write_entry():
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("entry text must be 1 to 160 characters")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("entry text must be exactly one line")
    TEXT.encode("utf-8")  # gate reads the file as UTF-8; fail early if not
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    write_entry()
