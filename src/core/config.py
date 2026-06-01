#!/usr/bin/env python3
"""
WallPilot Configuration Manager
Manages application settings, wallpaper collections, and user preferences.
"""

import os
import json
import copy
import platform
from pathlib import Path
from typing import Optional, List, Dict, Any


class WallPilotConfig:
    """Manages WallPilot configuration and settings."""

    DEFAULT_CONFIG = {
        "version": "1.0.0",
        "wallpaper": {
            "current_type": "static",  # static, video, slideshow, online
            "current_path": "",
            "video_path": "",
            "slideshow_paths": [],
            "slideshow_interval": 300,  # seconds
            "online_source": "wallhaven",
            "online_resolution": "1920x1080",
            "online_category": "nature",
        },
        "monitor": {
            "enabled": True,
            "animation_speed": "auto",  # auto, slow, normal, fast
            "show_cpu": True,
            "show_ram": True,
            "update_interval": 2.0,  # seconds
        },
        "general": {
            "start_on_boot": False,
            "minimize_to_tray": True,
            "language": "en",
            "theme": "system",  # light, dark, system
            "log_level": "INFO",
        },
        "hotkeys": {
            "next_wallpaper": "Ctrl+Alt+N",
            "pause_slideshow": "Ctrl+Alt+P",
            "toggle_monitor": "Ctrl+Alt+M",
            "show_window": "Ctrl+Alt+W",
        }
    }

    def __init__(self, config_path: Optional[str] = None):
        """Initialize configuration.

        Args:
            config_path: Custom config file path. If None, uses default location.
        """
        self.version = "1.0.0"
        # If a custom config_path is provided, derive config_dir from it
        if config_path:
            self.config_dir = os.path.dirname(os.path.abspath(config_path))
        else:
            self.config_dir = self._get_config_dir()
        self.config_path = config_path or os.path.join(
            self.config_dir, "wallpilot_config.json"
        )
        self.wallpaper_dir = os.path.join(self.config_dir, "wallpapers")
        self.cache_dir = os.path.join(self.config_dir, "cache")
        self.log_dir = os.path.join(self.config_dir, "logs")

        self._ensure_dirs()
        self.config = self._load_config()

    def _get_config_dir(self) -> str:
        """Get platform-specific configuration directory."""
        system = platform.system()
        if system == "Windows":
            base = os.environ.get("APPDATA", os.path.expanduser("~"))
            return os.path.join(base, "WallPilot")
        elif system == "Darwin":
            return os.path.expanduser("~/Library/Application Support/WallPilot")
        else:
            return os.path.expanduser("~/.config/wallpilot")

    def _ensure_dirs(self) -> None:
        """Ensure all required directories exist."""
        for d in [self.config_dir, self.wallpaper_dir, self.cache_dir, self.log_dir]:
            Path(d).mkdir(parents=True, exist_ok=True)

    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file, or create default."""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                # Merge with defaults to ensure all keys exist
                return self._merge_config(self.DEFAULT_CONFIG, loaded)
            except (json.JSONDecodeError, IOError):
                pass
        return copy.deepcopy(self.DEFAULT_CONFIG)

    def _merge_config(self, default: Dict, loaded: Dict) -> Dict:
        """Recursively merge loaded config with defaults."""
        result = copy.deepcopy(default)
        for key, value in loaded.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_config(result[key], value)
            else:
                result[key] = value
        return result

    def save(self) -> None:
        """Save current configuration to file."""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Warning: Failed to save config: {e}")

    def get(self, section: str, key: str, default: Any = None) -> Any:
        """Get a configuration value.

        Args:
            section: Config section name (e.g., 'wallpaper', 'monitor')
            key: Config key name
            default: Default value if key not found
        """
        return self.config.get(section, {}).get(key, default)

    def set(self, section: str, key: str, value: Any) -> None:
        """Set a configuration value.

        Args:
            section: Config section name
            key: Config key name
            value: Value to set
        """
        if section not in self.config:
            self.config[section] = {}
        self.config[section][key] = value
        self.save()

    def get_wallpaper_paths(self) -> List[str]:
        """Get all wallpaper file paths from the wallpaper directory."""
        supported = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.svg'}
        paths = []
        if os.path.exists(self.wallpaper_dir):
            for f in os.listdir(self.wallpaper_dir):
                if Path(f).suffix.lower() in supported:
                    paths.append(os.path.join(self.wallpaper_dir, f))
        return sorted(paths)

    def add_wallpaper(self, path: str) -> bool:
        """Add a wallpaper file to the collection.

        Args:
            path: Source file path to copy

        Returns:
            True if successful, False otherwise
        """
        try:
            import shutil
            if os.path.isfile(path):
                dest = os.path.join(
                    self.wallpaper_dir, os.path.basename(path)
                )
                shutil.copy2(path, dest)
                return True
        except (IOError, shutil.SameFileError):
            pass
        return False

    def remove_wallpaper(self, path: str) -> bool:
        """Remove a wallpaper from the collection."""
        try:
            if os.path.exists(path) and path.startswith(self.wallpaper_dir):
                os.remove(path)
                return True
        except IOError:
            pass
        return False
