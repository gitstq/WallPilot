#!/usr/bin/env python3
"""
Tests for WallPilot Utility Functions
"""

import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

from src.utils.helpers import (
    is_image_file, is_video_file, get_file_size_str,
    get_supported_image_extensions, get_supported_video_extensions,
    format_duration, check_dependencies, get_platform_info
)


class TestHelpers:
    """Test utility helper functions."""

    def test_is_image_file(self):
        assert is_image_file("test.jpg") is True
        assert is_image_file("test.png") is True
        assert is_image_file("test.jpeg") is True
        assert is_image_file("test.webp") is True
        assert is_image_file("test.bmp") is True
        assert is_image_file("test.gif") is True
        assert is_image_file("test.mp4") is False
        assert is_image_file("test.txt") is False

    def test_is_video_file(self):
        assert is_video_file("test.mp4") is True
        assert is_video_file("test.mkv") is True
        assert is_video_file("test.avi") is True
        assert is_video_file("test.mov") is True
        assert is_video_file("test.jpg") is False
        assert is_video_file("test.txt") is False

    def test_get_file_size_str(self):
        with tempfile.NamedTemporaryFile(delete=False, suffix='.txt') as f:
            f.write(b'x' * 1024)  # 1KB
            path = f.name

        try:
            result = get_file_size_str(path)
            assert "KB" in result or "1.0 KB" == result
        finally:
            os.unlink(path)

    def test_format_duration(self):
        assert format_duration(5) == "5s"
        assert format_duration(90) == "1m 30s"
        assert format_duration(3700) == "1h 1m"

    def test_get_platform_info(self):
        info = get_platform_info()
        assert 'system' in info
        assert 'python_version' in info
        assert info['system'] in ('Windows', 'Linux', 'Darwin')

    def test_check_dependencies(self):
        deps = check_dependencies()
        assert 'PyQt6' in deps
        assert 'psutil' in deps
        assert 'mpv' in deps
        # At minimum, these should be boolean
        for v in deps.values():
            assert isinstance(v, bool)

    def test_supported_extensions(self):
        img_exts = get_supported_image_extensions()
        assert '.jpg' in img_exts
        assert '.png' in img_exts

        vid_exts = get_supported_video_extensions()
        assert '.mp4' in vid_exts
        assert '.mkv' in vid_exts


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
