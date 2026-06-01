#!/usr/bin/env python3
"""
System Monitor - CPU/RAM monitoring with tray animation
Provides lightweight system resource monitoring with animated tray icon.
"""

import os
import sys
import math
import time
import platform
from typing import Optional, Tuple

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False


class SystemMonitor:
    """Lightweight system resource monitor."""

    def __init__(self, update_interval: float = 2.0):
        """Initialize system monitor.

        Args:
            update_interval: Seconds between metric updates
        """
        self.update_interval = update_interval
        self._cpu_percent = 0.0
        self._ram_percent = 0.0
        self._ram_used_gb = 0.0
        self._ram_total_gb = 0.0
        self._last_update = 0

    def update(self) -> None:
        """Update system metrics."""
        if not HAS_PSUTIL:
            return

        now = time.time()
        if now - self._last_update < self.update_interval:
            return

        try:
            self._cpu_percent = psutil.cpu_percent(interval=0.5)
            mem = psutil.virtual_memory()
            self._ram_percent = mem.percent
            self._ram_total_gb = mem.total / (1024 ** 3)
            self._ram_used_gb = mem.used / (1024 ** 3)
            self._last_update = now
        except Exception:
            pass

    @property
    def cpu_percent(self) -> float:
        """Get current CPU usage percentage."""
        self.update()
        return self._cpu_percent

    @property
    def ram_percent(self) -> float:
        """Get current RAM usage percentage."""
        self.update()
        return self._ram_percent

    @property
    def ram_used_gb(self) -> float:
        """Get current RAM usage in GB."""
        self.update()
        return self._ram_used_gb

    @property
    def ram_total_gb(self) -> float:
        """Get total RAM in GB."""
        self.update()
        return self._ram_total_gb

    def get_animation_frame(self, speed: str = "auto") -> int:
        """Get animation frame index based on CPU usage.

        Args:
            speed: Animation speed mode (auto, slow, normal, fast)

        Returns:
            Frame index (0-3 for running animation)
        """
        cpu = self.cpu_percent

        if speed == "auto":
            if cpu < 10:
                return 0  # Sleeping
            elif cpu < 30:
                return int(time.time() * 2) % 2  # Slow
            elif cpu < 70:
                return int(time.time() * 4) % 3  # Normal
            else:
                return int(time.time() * 8) % 4  # Fast
        elif speed == "slow":
            return int(time.time() * 2) % 3
        elif speed == "normal":
            return int(time.time() * 4) % 3
        elif speed == "fast":
            return int(time.time() * 8) % 4
        return 0

    def get_status_text(self) -> str:
        """Get formatted status text for tooltip."""
        cpu = self.cpu_percent
        ram = self.ram_percent
        ram_used = self.ram_used_gb
        ram_total = self.ram_total_gb

        bar_len = 15
        cpu_bar = self._make_bar(cpu, bar_len)
        ram_bar = self._make_bar(ram, bar_len)

        return (
            f"🖥️ WallPilot System Monitor\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"CPU  [{cpu_bar}] {cpu:.1f}%\n"
            f"RAM  [{ram_bar}] {ram:.1f}%\n"
            f"     {ram_used:.1f} / {ram_total:.1f} GB\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"OS: {platform.system()} {platform.release()}"
        )

    @staticmethod
    def _make_bar(percent: float, length: int) -> str:
        """Create a text-based progress bar."""
        filled = int(percent / 100 * length)
        empty = length - filled
        if percent < 50:
            return '█' * filled + '░' * empty
        elif percent < 80:
            return '▓' * filled + '░' * empty
        else:
            return '▓' * filled + '▒' * empty

    def get_color_for_usage(self, percent: float) -> str:
        """Get color indicator based on usage percentage.

        Args:
            percent: Usage percentage

        Returns:
            Color name: green, yellow, orange, red
        """
        if percent < 30:
            return "green"
        elif percent < 60:
            return "yellow"
        elif percent < 85:
            return "orange"
        else:
            return "red"
