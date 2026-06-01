#!/usr/bin/env python3
"""
Online Wallpaper Provider - Fetch wallpapers from online sources
Supports Wallhaven and other popular wallpaper APIs.
"""

import os
import json
import random
import urllib.request
import urllib.parse
import urllib.error
from typing import Optional, List, Dict
from pathlib import Path

from .config import WallPilotConfig


class OnlineWallpaperProvider:
    """Fetch wallpapers from online sources."""

    WALLHAVEN_BASE = "https://wallhaven.cc/api/v1"

    # Category mappings
    CATEGORIES = {
        "nature": "010",
        "architecture": "100",
        "people": "001",
        "animals": "011",
        "anime": "110",
        "games": "111",
        "all": "111",
    }

    # Purity filters
    PURITY = {
        "safe": "100",
        "sketchy": "110",
        "all": "111",
    }

    # Resolution options
    RESOLUTIONS = [
        "1920x1080", "2560x1440", "3840x2160",
        "1366x768", "1536x864", "1440x900",
        "1280x720", "1600x900", "2560x1080",
    ]

    def __init__(self, config: WallPilotConfig):
        """Initialize online wallpaper provider.

        Args:
            config: WallPilot configuration instance
        """
        self.config = config
        self.cache_dir = config.cache_dir
        self._api_key = ""  # Optional Wallhaven API key

    def search_wallpapers(
        self,
        query: str = "",
        category: str = "nature",
        resolution: str = "1920x1080",
        purity: str = "safe",
        count: int = 10
    ) -> List[Dict]:
        """Search wallpapers from Wallhaven.

        Args:
            query: Search keywords
            category: Category filter
            resolution: Preferred resolution
            purity: Content purity filter
            count: Number of results

        Returns:
            List of wallpaper info dicts
        """
        params = {
            'apikey': self._api_key,
            'q': query,
            'categories': self.CATEGORIES.get(category, '010'),
            'purity': self.PURITY.get(purity, '100'),
            'resolutions': resolution,
            'sorting': 'random',
            'order': 'desc',
        }

        url = f"{self.WALLHAVEN_BASE}/search?{urllib.parse.urlencode(params)}"

        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'WallPilot/1.0'
            })
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read().decode('utf-8'))

            wallpapers = []
            for item in data.get('data', [])[:count]:
                wallpaper = {
                    'id': item.get('id'),
                    'url': item.get('path', ''),
                    'thumb': item.get('thumbs', {}).get('large', ''),
                    'resolution': item.get('resolution', ''),
                    'category': item.get('category', ''),
                    'colors': item.get('colors', []),
                    'tags': [t.get('name', '') for t in item.get('tags', [])],
                }
                wallpapers.append(wallpaper)
            return wallpapers

        except (urllib.error.URLError, json.JSONDecodeError, KeyError) as e:
            print(f"Error searching wallpapers: {e}")
            return []

    def download_wallpaper(self, url: str, save_name: Optional[str] = None) -> Optional[str]:
        """Download a wallpaper to the collection.

        Args:
            url: Direct URL to the wallpaper image
            save_name: Custom filename. If None, generates from URL.

        Returns:
            Local file path if successful, None otherwise
        """
        try:
            if not save_name:
                save_name = os.path.basename(
                    urllib.parse.urlparse(url).path
                ) or f"wallpaper_{int(time.time())}.jpg"

            save_path = os.path.join(self.config.wallpaper_dir, save_name)

            req = urllib.request.Request(url, headers={
                'User-Agent': 'WallPilot/1.0'
            })
            with urllib.request.urlopen(req, timeout=30) as resp:
                with open(save_path, 'wb') as f:
                    f.write(resp.read())

            return save_path

        except (urllib.error.URLError, IOError) as e:
            print(f"Error downloading wallpaper: {e}")
            return None

    def get_random_online_wallpaper(
        self,
        category: str = "nature",
        resolution: str = "1920x1080"
    ) -> Optional[str]:
        """Get and download a random wallpaper from online source.

        Args:
            category: Wallpaper category
            resolution: Preferred resolution

        Returns:
            Local file path if successful, None otherwise
        """
        wallpapers = self.search_wallpapers(
            category=category,
            resolution=resolution,
            count=5
        )
        if wallpapers:
            # Pick a random one from results
            wp = random.choice(wallpapers)
            return self.download_wallpaper(wp['url'])
        return None

    def get_categories(self) -> Dict[str, str]:
        """Get available wallpaper categories."""
        return {
            "all": "🌐 All",
            "nature": "🌿 Nature",
            "architecture": "🏛️ Architecture",
            "people": "👤 People",
            "animals": "🐾 Animals",
            "anime": "🎨 Anime",
            "games": "🎮 Games",
        }

    def get_resolutions(self) -> List[str]:
        """Get available resolution options."""
        return self.RESOLUTIONS.copy()


# Need time import
import time
