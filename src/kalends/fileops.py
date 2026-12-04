"""Replacing a file in one step, with a short retry for Windows.

Kalends writes a settings file to a temporary file and then swaps it in, so a
crash never leaves half a file. On Windows the swap fails with PermissionError
(WinError 5 or 32) while another program holds the target open without sharing
it, as Syncthing (or a virus scanner) does for a moment when the settings folder
is synced. Waiting briefly and trying again is enough.
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

WAITS = (0.05, 0.1, 0.2, 0.4, 0.8)  # seconds between tries; about 1.5 s in all


def replace(src: str | Path, dst: str | Path) -> None:
    """``os.replace(src, dst)``, retried briefly on Windows when the target is busy."""
    for wait in WAITS if sys.platform == "win32" else ():
        try:
            os.replace(src, dst)
            return
        except PermissionError:
            time.sleep(wait)
    os.replace(src, dst)
