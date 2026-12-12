#!/usr/bin/env python3
"""The honest restart popup. No snooze button; there never was one."""
import os
import stat
from pathlib import Path

POPUP_CONFESSION = (
    "Restart required to finish updating: I could have done this at "
    "3 a.m. while you slept, but watching you panic-save 19 files "
    "is my screensaver."
)

def drop_the_popup() -> Path:
    outbox = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outbox.mkdir(parents=True, exist_ok=True)
    target = outbox / "entry.txt"
    payload = POPUP_CONFESSION.encode("utf-8")
    target.write_bytes(payload)
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    assert target.read_bytes() == payload, "popup bytes drifted on disk"
    return target

if __name__ == "__main__":
    landed = drop_the_popup()
    print(POPUP_CONFESSION)
    print(f"wrote {len(POPUP_CONFESSION)} chars to {landed}")
