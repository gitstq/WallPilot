#!/usr/bin/env python3
"""
Utility functions for WallPilot
Common helper functions used across modules.
"""

import os
import sys
import platform
from pathlib import Path
from typing import Optional, List


def get_supported_image_extensions() -> set:
    """Get set of supported image file extensions."""
    return {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.svg', '.tiff', '.ico'}


def get_supported_video_extensions() -> set:
    """Get set of supported video file extensions."""
    return {'.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm'}


def is_image_file(path: str) -> bool:
    """Check if a file is a supported image format."""
    return Path(path).suffix.lower() in get_supported_image_extensions()


def is_video_file(path: str) -> bool:
    """Check if a file is a supported video format."""
    return Path(path).suffix.lower() in get_supported_video_extensions()


def get_file_size_str(path: str) -> str:
    """Get human-readable file size string."""
    size = os.path.getsize(path)
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def get_platform_info() -> dict:
    """Get platform-specific information."""
    return {
        'system': platform.system(),
        'release': platform.release(),
        'version': platform.version(),
        'machine': platform.machine(),
        'processor': platform.processor(),
        'python_version': platform.python_version(),
    }


def check_dependencies() -> dict:
    """Check for optional dependencies and return availability status."""
    deps = {}

    # PyQt6
    try:
        import PyQt6
        deps['PyQt6'] = True
    except ImportError:
        deps['PyQt6'] = False

    # psutil
    try:
        import psutil
        deps['psutil'] = True
    except ImportError:
        deps['psutil'] = False

    # mpv (for video wallpapers)
    try:
        import shutil
        deps['mpv'] = shutil.which('mpv') is not None
    except Exception:
        deps['mpv'] = False

    return deps


def format_duration(seconds: int) -> str:
    """Format seconds into human-readable duration."""
    if seconds < 60:
        return f"{seconds}s"
    elif seconds < 3600:
        return f"{seconds // 60}m {seconds % 60}s"
    else:
        hours = seconds // 3600
        mins = (seconds % 3600) // 60
        return f"{hours}h {mins}m"
