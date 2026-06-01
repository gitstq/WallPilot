#!/usr/bin/env python3
"""
Tray Icon Manager - Animated system tray icon with CPU/RAM monitoring
Creates animated tray icons that change based on system resource usage.
"""

import os
import math
import time
from typing import Optional

from PyQt6.QtWidgets import QSystemTrayIcon, QMenu
from PyQt6.QtCore import QTimer, QSize, Qt
from PyQt6.QtGui import QIcon, QPixmap, QPainter, QColor, QFont, QBrush, QPen


class AnimatedTrayIcon:
    """Manages animated system tray icon with system monitoring."""

    # Animation frames for different states
    FRAMES_SLEEPING = ["😴"]  # CPU < 10%
    FRAMES_SLOW = ["🐱", "😺"]  # CPU 10-30%
    FRAMES_NORMAL = ["🐱", "😺", "😸"]  # CPU 30-70%
    FRAMES_FAST = ["🐱", "😺", "😸", "😹"]  # CPU > 70%

    def __init__(self, tray_icon: QSystemTrayIcon, update_interval: int = 500):
        """Initialize animated tray icon.

        Args:
            tray_icon: The system tray icon to animate
            update_interval: Animation frame interval in milliseconds
        """
        self.tray_icon = tray_icon
        self.update_interval = update_interval
        self._frame_index = 0
        self._current_frames = self.FRAMES_SLEEPING
        self._cpu_percent = 0.0
        self._ram_percent = 0.0

        # Animation timer
        self._anim_timer = QTimer()
        self._anim_timer.timeout.connect(self._animate)

    def start(self):
        """Start the animation."""
        self._anim_timer.start(self.update_interval)

    def stop(self):
        """Stop the animation."""
        self._anim_timer.stop()

    def update_metrics(self, cpu: float, ram: float):
        """Update system metrics and adjust animation.

        Args:
            cpu: CPU usage percentage
            ram: RAM usage percentage
        """
        self._cpu_percent = cpu
        self._ram_percent = ram

        # Select animation frames based on CPU usage
        if cpu < 10:
            self._current_frames = self.FRAMES_SLEEPING
            self._anim_timer.setInterval(2000)  # Slow update when sleeping
        elif cpu < 30:
            self._current_frames = self.FRAMES_SLOW
            self._anim_timer.setInterval(1000)
        elif cpu < 70:
            self._current_frames = self.FRAMES_NORMAL
            self._anim_timer.setInterval(500)
        else:
            self._current_frames = self.FRAMES_FAST
            self._anim_timer.setInterval(250)

    def _animate(self):
        """Advance to next animation frame."""
        self._frame_index = (self._frame_index + 1) % len(self._current_frames)
        self._render_frame()

    def _render_frame(self):
        """Render the current frame as a tray icon."""
        size = 64
        pixmap = QPixmap(size, size)
        pixmap.fill(QColor(0, 0, 0, 0))

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Background circle with color based on CPU usage
        if self._cpu_percent < 30:
            bg_color = QColor("#4CAF50")  # Green
        elif self._cpu_percent < 60:
            bg_color = QColor("#FFC107")  # Yellow
        elif self._cpu_percent < 85:
            bg_color = QColor("#FF9800")  # Orange
        else:
            bg_color = QColor("#f44336")  # Red

        painter.setBrush(QBrush(bg_color))
        painter.setPen(QPen(bg_color.darker(120), 2))
        painter.drawEllipse(2, 2, size - 4, size - 4)

        # Draw "W" letter
        painter.setPen(QColor("white"))
        painter.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "W")

        # Draw small CPU indicator bar at bottom
        bar_width = int((size - 8) * self._cpu_percent / 100)
        bar_color = bg_color
        painter.setBrush(QBrush(bar_color.lighter(130)))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(4, size - 10, bar_width, 6, 3, 3)

        painter.end()
        self.tray_icon.setIcon(QIcon(pixmap))

    def get_tooltip_text(self) -> str:
        """Generate tooltip text with system info."""
        return (
            f"🚀 WallPilot\n"
            f"CPU: {self._cpu_percent:.1f}%\n"
            f"RAM: {self._ram_percent:.1f}%"
        )
