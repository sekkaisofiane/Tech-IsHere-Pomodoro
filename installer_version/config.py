"""Configuration handling for Tech Is Here Pomodoro.

This module is responsible for loading and saving user configuration to a
JSON file stored in the user home directory. The configuration stores
durations for the work session, short break and long break as well as
whether sound notifications are enabled.  It also maintains statistics
about the number of pomodoro cycles completed to date.  All values
persisted in the configuration file are optional; defaults are applied
whenever a key is missing.  The file is created on first run.

The configuration path defaults to ``~/.techishere_pomodoro.json`` but can be
overridden via the ``TECHISHERE_POMODORO_CONFIG`` environment variable.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, asdict
from typing import Any, Dict

DEFAULT_CONFIG_PATH = os.path.expanduser(
    os.getenv("TECHISHERE_POMODORO_CONFIG", "~/.techishere_pomodoro.json")
)

@dataclass
class PomodoroSettings:
    """Dataclass representing configurable settings for the timer."""

    work_minutes: int = 25
    short_break_minutes: int = 5
    long_break_minutes: int = 15
    cycles_before_long_break: int = 4
    enable_sound: bool = False

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PomodoroSettings":
        """Create settings from a dictionary, applying defaults where needed."""
        return cls(
            work_minutes=int(data.get("work_minutes", cls.work_minutes)),
            short_break_minutes=int(data.get("short_break_minutes", cls.short_break_minutes)),
            long_break_minutes=int(data.get("long_break_minutes", cls.long_break_minutes)),
            cycles_before_long_break=int(
                data.get("cycles_before_long_break", cls.cycles_before_long_break)
            ),
            enable_sound=bool(data.get("enable_sound", cls.enable_sound)),
        )

@dataclass
class PomodoroStats:
    """Dataclass representing pomodoro usage statistics."""

    completed_cycles: int = 0

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PomodoroStats":
        return cls(completed_cycles=int(data.get("completed_cycles", cls.completed_cycles)))

def load_config(path: str = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    """Load configuration from JSON file located at ``path``.

    If the file does not exist or is corrupt, default values will be
    returned.  The configuration includes both settings and stats.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    settings = PomodoroSettings.from_dict(data.get("settings", {}))
    stats = PomodoroStats.from_dict(data.get("stats", {}))
    return {"settings": settings, "stats": stats}

def save_config(settings: PomodoroSettings, stats: PomodoroStats, path: str = DEFAULT_CONFIG_PATH) -> None:
    """Persist configuration to disk."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = {
        "settings": asdict(settings),
        "stats": asdict(stats),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)