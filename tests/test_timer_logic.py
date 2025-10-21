"""Unit tests for the Pomodoro timer logic using ``unittest``."""

import os
import unittest
import tempfile

from tech_ishere_pomodoro.src.timer_logic import PomodoroTimer, TimerMode
from tech_ishere_pomodoro.src.config import PomodoroSettings, PomodoroStats, save_config, load_config

class TestTimerLogic(unittest.TestCase):
    def test_reset_and_skip(self):
        settings = PomodoroSettings(work_minutes=1, short_break_minutes=1, long_break_minutes=2, cycles_before_long_break=2)
        stats = PomodoroStats()
        ticks = []

        def on_tick(remaining, mode):
            ticks.append((remaining, mode))

        completed = []

        def on_cycle_complete(mode):
            completed.append(mode)

        timer = PomodoroTimer(settings, stats, on_tick, on_cycle_complete)
        self.assertEqual(timer.mode, TimerMode.WORK)
        self.assertEqual(timer.remaining_seconds, 60)
        timer.reset()
        self.assertEqual(timer.remaining_seconds, 60)
        timer.skip()
        self.assertEqual(timer.mode, TimerMode.SHORT_BREAK)
        self.assertEqual(timer.remaining_seconds, 60)
        timer.skip()
        self.assertEqual(timer.mode, TimerMode.WORK)
        self.assertEqual(timer.remaining_seconds, 60)

    def test_long_break_transition(self):
        settings = PomodoroSettings(work_minutes=1, short_break_minutes=1, long_break_minutes=2, cycles_before_long_break=2)
        stats = PomodoroStats()
        timer = PomodoroTimer(settings, stats, lambda *_: None, lambda *_: None)
        timer._switch_mode()  # Work -> Short break
        self.assertEqual(timer.mode, TimerMode.SHORT_BREAK)
        timer._switch_mode()  # Short break -> Work
        self.assertEqual(timer.mode, TimerMode.WORK)
        timer._switch_mode()  # Work -> Long break
        self.assertEqual(timer.mode, TimerMode.LONG_BREAK)
        self.assertEqual(timer.remaining_seconds, 2 * 60)

    def test_persistence(self):
        settings = PomodoroSettings(work_minutes=10, short_break_minutes=3, long_break_minutes=7, cycles_before_long_break=3, enable_sound=True)
        stats = PomodoroStats(completed_cycles=5)
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")
            save_config(settings, stats, path=config_path)
            loaded = load_config(path=config_path)
            loaded_settings = loaded["settings"]
            loaded_stats = loaded["stats"]
            self.assertEqual(loaded_settings.work_minutes, 10)
            self.assertEqual(loaded_settings.short_break_minutes, 3)
            self.assertEqual(loaded_settings.long_break_minutes, 7)
            self.assertEqual(loaded_settings.cycles_before_long_break, 3)
            self.assertTrue(loaded_settings.enable_sound)
            self.assertEqual(loaded_stats.completed_cycles, 5)

if __name__ == "__main__":
    unittest.main()