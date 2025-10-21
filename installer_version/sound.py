"""Sound notification utilities for Tech Is Here Pomodoro.

Stdlib only. On Windows uses winsound; elsewhere emits terminal bell.
Failures are ignored silently.
"""
from __future__ import annotations

import sys

def play_notification(enable_sound: bool) -> None:
    """Play a short notification sound if enabled."""
    if not enable_sound:
        return
    try:
        if sys.platform.startswith("win"):
            # Prefer a short tone; fall back to default system beep.
            import winsound  # type: ignore
            try:
                winsound.Beep(880, 120)  # freq Hz, duration ms
            except Exception:
                winsound.MessageBeep(winsound.MB_OK)
        else:
            # POSIX terminals: ASCII bell
            # Note: may be ignored if terminal sounds are disabled.
            sys.stdout.write("\a")
            sys.stdout.flush()
    except Exception:
        # Never crash the app for a sound failure.
        pass
