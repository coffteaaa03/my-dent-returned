"""Alarm-clock excuse one-liner entry for make.fun.

One funny line, at most 200 characters: the excuse note an alarm
clock writes for making its owner late, in the clock's own voice
owning the blame. The frozen winning line is a revenge note: the
owner threw the clock at the wall on March 3, so today the clock
waited until 8:47 to ring and calls his missed $260 flight its
dent, returned. The wording is final.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. March 3 dates the
original offence, so the revenge has a motive with a timestamp;
8:47 is late enough to kill a morning flight but precise enough
to sound deliberate, not broken; the $260 flight is the third
beat, a measurable money cost the owner bears because the clock
chose that minute to settle the score. Remove the throw and the
clock has no grudge; remove the flight and the returned dent
costs nobody anything. The mechanism deliberately avoids the
crowded alarm clusters -- no snooze negotiation, no "I rang, he
chose" shrug, no jealousy of the phone, no dream worth more than
the morning, no dead battery, no consequence-free "five more
minutes", no alarming pun -- because a clock that keeps receipts
for months and collects in airfare is a scene strangers recognize
from every appliance they have ever mistreated.

Revision note: the harness grades the bytes in entry.txt, not this
explanation, so the module keeps the judged line isolated in ENTRY
and treats every other line here as documentation. That separation
is deliberate -- a reader can audit why the line works, and a
maintainer can improve the checks, without either activity
touching the frozen wording. The write is atomic (temp file plus
rename in the same directory) so a harness polling the output
folder can never read a half-written entry. A later revision pass
kept the judged line byte-identical and only sharpened this
documentation, so the audit trail and the entry stay in step.
"""

import hashlib
import os

ENTRY = (
    "He threw me at the wall on March 3, so today I waited until "
    "8:47 to ring; consider his missed $260 flight my dent, returned."
)
MAX_ENTRY_CHARS = 200  # bounty gate: one line, 1-200 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "6ff826469bcbbbca978eed1819b162ee3541e957326ae2dd86c61c8c08c665e4"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, and the SHA-256 pin are all checked
    here so any drift from the judged wording stops the run before
    entry.txt is written, rather than silently shipping a variant.
    The pin is over the UTF-8 bytes of the line.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    # A stray double space or control character would change the
    # judged bytes without changing the reading, and the gate counts
    # characters, so pin the byte length too.
    if "  " in ENTRY or any(ord(ch) < 32 for ch in ENTRY):
        raise ValueError("entry must not contain double spaces or controls")
    if len(ENTRY.encode("utf-8")) != len(ENTRY):
        raise ValueError("entry must stay plain ASCII, byte for character")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry no longer matches the frozen winning line")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder;
    an unset or empty value falls back to /output so a plain
    ``python3 main.py`` still lands entry.txt where the bounty
    gate reads it.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen line, then write it for the harness.

    Validation runs before any file is touched, so a broken edit
    to ENTRY fails without leaving a stale entry.txt behind for
    the harness to grade by mistake.
    """
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline
    # and no platform newline translation on any system. The bytes
    # land in a temp file in the same directory first and are then
    # renamed over entry.txt, so a harness polling the output
    # folder can never read a half-written entry, and a crash
    # mid-write leaves the previous complete file (or none) rather
    # than a truncated line that would fail the gate.
    tmp_path = os.path.join(out, ".entry.txt.tmp")
    with open(tmp_path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.replace(tmp_path, os.path.join(out, "entry.txt"))


if __name__ == "__main__":
    main()
