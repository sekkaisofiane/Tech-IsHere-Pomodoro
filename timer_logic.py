"""Core timing logic for the Tech Is Here Pomodoro application.

Finite-state machine for Pomodoro cycles. Provides PomodoroTimer with
start/pause/reset/skip, cycle counting, and callbacks for UI updates.
"""
from __future__ import annotations

import enum
import time
import threading
from dataclasses import dataclass, field
from typing import Callable, Optional

from config import PomodoroSettings, PomodoroStats

class TimerMode(enum.Enum):
    WORK = "Work"
    SHORT_BREAK = "Short Break"
    LONG_BREAK = "Long Break"


@dataclass
class PomodoroTimer:
    """Timer class for Pomodoro technique with work and break intervals."""
    settings: PomodoroSettings
    stats: PomodoroStats
    on_tick: Callable[[int, TimerMode], None]          # called every second
    on_cycle_complete: Callable[[TimerMode], None]     # called when an interval ends
    _mode: TimerMode = field(init=False, default=TimerMode.WORK)
    _remaining_seconds: int = field(init=False)
    _running: bool = field(init=False, default=False)
    _pause_event: threading.Event = field(init=False, default_factory=threading.Event)
    _thread: Optional[threading.Thread] = field(init=False, default=None)
    _completed_in_current_set: int = field(init=False, default=0)

    def __post_init__(self) -> None:
        self._remaining_seconds = max(0, self.settings.work_minutes * 60)

    @property
    def mode(self) -> TimerMode:
        return self._mode

    @property
    def remaining_seconds(self) -> int:
        return max(0, self._remaining_seconds)

    @property
    def running(self) -> bool:
        return self._running

    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._pause_event.clear()
        if self._thread is None or not self._thread.is_alive():
            self._thread = threading.Thread(target=self._run_loop, daemon=True)
            self._thread.start()

    def pause(self) -> None:
        if not self._running:
            return
        self._running = False
        self._pause_event.set()

    def reset(self) -> None:
        self.pause()
        self._remaining_seconds = self._duration_for(self._mode)
        self._safe_tick()

    def skip(self) -> None:
        self.pause()
        self._advance_mode()
        self._safe_tick()

    def _run_loop(self) -> None:
        next_tick = time.monotonic()
        while self._running and not self._pause_event.is_set():
            now = time.monotonic()
            if now >= next_tick:
                next_tick = now + 1.0
                self._remaining_seconds -= 1
                if self._remaining_seconds <= 0:
                    self._safe_cycle_complete()
                    self._advance_mode()
                self._safe_tick()
            else:
                time.sleep(min(0.05, max(0.0, next_tick - now)))
        self._safe_tick()

    def _advance_mode(self) -> None:
        if self._mode == TimerMode.WORK:
            self.stats.completed_cycles += 1
            self._completed_in_current_set += 1
            if self._completed_in_current_set >= self.settings.cycles_before_long_break:
                self._mode = TimerMode.LONG_BREAK
                self._remaining_seconds = self._duration_for(TimerMode.LONG_BREAK)
                self._completed_in_current_set = 0
            else:
                self._mode = TimerMode.SHORT_BREAK
                self._remaining_seconds = self._duration_for(TimerMode.SHORT_BREAK)
        else:
            self._mode = TimerMode.WORK
            self._remaining_seconds = self._duration_for(TimerMode.WORK)
        if self._running:
            self._pause_event.clear()

    def _duration_for(self, mode: TimerMode) -> int:
        if mode == TimerMode.WORK:
            return max(0, self.settings.work_minutes * 60)
        if mode == TimerMode.SHORT_BREAK:
            return max(0, self.settings.short_break_minutes * 60)
        return max(0, self.settings.long_break_minutes * 60)

    # --- safe callback wrappers ---
    def _safe_tick(self) -> None:
        try:
            self.on_tick(self.remaining_seconds, self._mode)
        except Exception:
            pass

    def _safe_cycle_complete(self, ) -> None:
        try:
            self.on_cycle_complete(self._mode)
        except Exception:
            pass
