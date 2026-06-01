#!/usr/bin/env python3
"""
Tests for WallPilot Configuration Manager
"""

import os
import sys
import json
import tempfile
import shutil
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

from src.core.config import WallPilotConfig


class TestWallPilotConfig:
    """Test configuration management."""

    def test_default_config(self):
        """Test default configuration is loaded correctly."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, 'test_config.json')
            config = WallPilotConfig(config_path=config_path)

            assert config.version == "1.0.0"
            assert config.get('wallpaper', 'current_type') == 'static'
            assert config.get('monitor', 'enabled') is True
            assert config.get('general', 'language') == 'en'

    def test_set_and_get(self):
        """Test setting and getting configuration values."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, 'test_config.json')
            config = WallPilotConfig(config_path=config_path)

            config.set('wallpaper', 'current_type', 'video')
            assert config.get('wallpaper', 'current_type') == 'video'

            config.set('general', 'theme', 'dark')
            assert config.get('general', 'theme') == 'dark'

    def test_save_and_reload(self):
        """Test configuration persistence."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, 'test_config.json')
            config = WallPilotConfig(config_path=config_path)

            config.set('wallpaper', 'current_type', 'slideshow')
            config.set('general', 'language', 'zh')

            # Reload from file
            config2 = WallPilotConfig(config_path=config_path)
            assert config2.get('wallpaper', 'current_type') == 'slideshow'
            assert config2.get('general', 'language') == 'zh'

    def test_wallpaper_collection(self):
        """Test wallpaper collection management."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, 'test_config.json')
            config = WallPilotConfig(config_path=config_path)

            # Initially empty
            assert len(config.get_wallpaper_paths()) == 0

            # Add test wallpaper
            test_img = os.path.join(tmpdir, 'test.jpg')
            Path(test_img).touch()
            assert config.add_wallpaper(test_img) is True

            # Verify added
            paths = config.get_wallpaper_paths()
            assert len(paths) == 1
            assert paths[0].endswith('test.jpg')

    def test_config_merge(self):
        """Test partial config is merged with defaults."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, 'test_config.json')
            # Write partial config
            with open(config_path, 'w') as f:
                json.dump({'wallpaper': {'current_type': 'video'}}, f)

            config = WallPilotConfig(config_path=config_path)
            # Overridden value
            assert config.get('wallpaper', 'current_type') == 'video'
            # Default value still present (from DEFAULT_CONFIG, not file)
            assert config.get('monitor', 'enabled') is True
            # language should be 'en' from default merge
            assert config.get('general', 'language') == 'en'

    def test_dirs_created(self):
        """Test required directories are created."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, 'test_config.json')
            config = WallPilotConfig(config_path=config_path)

            assert os.path.isdir(config.config_dir)
            assert os.path.isdir(config.wallpaper_dir)
            assert os.path.isdir(config.cache_dir)
            assert os.path.isdir(config.log_dir)


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
