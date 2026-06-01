#!/usr/bin/env python3
"""
Tests for System Monitor
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

from src.core.system_monitor import SystemMonitor


class TestSystemMonitor:
    """Test system monitoring functionality."""

    def test_initialization(self):
        monitor = SystemMonitor(update_interval=1.0)
        assert monitor.update_interval == 1.0

    def test_cpu_percent(self):
        monitor = SystemMonitor()
        cpu = monitor.cpu_percent
        assert 0.0 <= cpu <= 100.0

    def test_ram_percent(self):
        monitor = SystemMonitor()
        ram = monitor.ram_percent
        assert 0.0 <= ram <= 100.0

    def test_animation_frame(self):
        monitor = SystemMonitor()
        frame = monitor.get_animation_frame("auto")
        assert isinstance(frame, int)

    def test_animation_frame_speeds(self):
        monitor = SystemMonitor()
        for speed in ["slow", "normal", "fast", "auto"]:
            frame = monitor.get_animation_frame(speed)
            assert isinstance(frame, int)

    def test_status_text(self):
        monitor = SystemMonitor()
        text = monitor.get_status_text()
        assert "CPU" in text
        assert "RAM" in text

    def test_color_for_usage(self):
        monitor = SystemMonitor()
        assert monitor.get_color_for_usage(10) == "green"
        assert monitor.get_color_for_usage(40) == "yellow"
        assert monitor.get_color_for_usage(75) == "orange"
        assert monitor.get_color_for_usage(95) == "red"

    def test_make_bar(self):
        bar = SystemMonitor._make_bar(50, 10)
        assert len(bar) == 10


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
