#!/usr/bin/env python3
"""
Wallpaper Engine - Core wallpaper management module
Handles static wallpapers, video live wallpapers, and slideshow rotation.
"""

import os
import sys
import random
import platform
import subprocess
from pathlib import Path
from typing import Optional, List

from .config import WallPilotConfig


class WallpaperEngine:
    """Core engine for managing and applying wallpapers."""

    def __init__(self, config: WallPilotConfig):
        """Initialize wallpaper engine.

        Args:
            config: WallPilot configuration instance
        """
        self.config = config
        self._current_video_process = None
        self._slideshow_timer = None
        self._slideshow_index = 0

    def set_static_wallpaper(self, path: str) -> bool:
        """Set a static image as desktop wallpaper.

        Args:
            path: Path to the image file

        Returns:
            True if successful
        """
        if not os.path.isfile(path):
            print(f"Error: File not found: {path}")
            return False

        system = platform.system()
        try:
            if system == "Windows":
                return self._set_wallpaper_windows(path)
            elif system == "Darwin":
                return self._set_wallpaper_macos(path)
            else:
                return self._set_wallpaper_linux(path)
        except Exception as e:
            print(f"Error setting wallpaper: {e}")
            return False

    def _set_wallpaper_windows(self, path: str) -> bool:
        """Set wallpaper on Windows using ctypes."""
        try:
            import ctypes
            abs_path = os.path.abspath(path)
            # SPI_SETDESKWALLPAPER = 20, SPIF_UPDATEINIFILE = 0x01, SPIF_SENDWININICHANGE = 0x02
            result = ctypes.windll.user32.SystemParametersInfoW(
                20, 0, abs_path, 0x01 | 0x02
            )
            return bool(result)
        except Exception as e:
            print(f"Windows wallpaper error: {e}")
            return False

    def _set_wallpaper_macos(self, path: str) -> bool:
        """Set wallpaper on macOS using osascript."""
        try:
            abs_path = os.path.abspath(path)
            script = (
                f'osascript -e \'tell application "System Events" '
                f'to set picture of every desktop to "{abs_path}"\''
            )
            result = subprocess.run(script, shell=True, capture_output=True, text=True)
            return result.returncode == 0
        except Exception as e:
            print(f"macOS wallpaper error: {e}")
            return False

    def _set_wallpaper_linux(self, path: str) -> bool:
        """Set wallpaper on Linux (supports GNOME, KDE, XFCE)."""
        abs_path = os.path.abspath(path)
        desktop = os.environ.get('XDG_CURRENT_DESKTOP', '').lower()

        try:
            if 'gnome' in desktop or 'ubuntu' in desktop or 'pop' in desktop:
                # GNOME / Ubuntu / Pop!_OS
                script = (
                    f'gsettings set org.gnome.desktop.background '
                    f'picture-uri "file://{abs_path}"'
                )
                subprocess.run(script, shell=True, capture_output=True)
                script2 = (
                    f'gsettings set org.gnome.desktop.background '
                    f'picture-uri-dark "file://{abs_path}"'
                )
                subprocess.run(script2, shell=True, capture_output=True)
                return True
            elif 'kde' in desktop or 'plasma' in desktop:
                # KDE Plasma
                script = (
                    f'dbus-send --session --dest=org.kde.plasmashell '
                    f'--type=method_call /PlasmaShell/org/kde/PlasmaShell '
                    f'org.kde.PlasmaShell.evaluateScript '
                    f'"string:var allDesktops = desktops();for (i=0;i<allDesktops.length;i++) '
                    f'{{d=allDesktops[i];d.wallpaperPlugin=\\"org.kde.image\\";'
                    f'd.currentConfigGroup=Array(\\"Wallpaper\\",\\"org.kde.image\\",\\"General\\");'
                    f'd.writeConfig(\\"Image\\",\\"file://{abs_path}\\")}}"'
                )
                subprocess.run(script, shell=True, capture_output=True)
                return True
            elif 'xfce' in desktop:
                # XFCE
                props = subprocess.run(
                    ['xfconf-query', '-c', 'xfce4-desktop', '-l'],
                    capture_output=True, text=True
                )
                for line in props.stdout.splitlines():
                    if '/last-image' in line:
                        subprocess.run(
                            ['xfconf-query', '-c', 'xfce4-desktop',
                             '-p', line.strip(), '-s', abs_path],
                            capture_output=True
                        )
                return True
            else:
                # Fallback: try feh for lightweight WMs
                try:
                    subprocess.run(
                        ['feh', '--bg-scale', abs_path],
                        capture_output=True
                    )
                    return True
                except FileNotFoundError:
                    print(f"Unsupported desktop environment: {desktop}")
                    return False
        except Exception as e:
            print(f"Linux wallpaper error: {e}")
            return False

    def set_video_wallpaper(self, path: str) -> bool:
        """Set a video as live wallpaper (platform-specific implementation).

        On Windows: Uses mpv player with wallpaper mode
        On macOS/Linux: Uses mpv player with pseudo-window

        Args:
            path: Path to the video file

        Returns:
            True if video playback started successfully
        """
        if not os.path.isfile(path):
            print(f"Error: Video file not found: {path}")
            return False

        # Stop any existing video wallpaper
        self.stop_video_wallpaper()

        system = platform.system()
        try:
            if system == "Windows":
                return self._set_video_wallpaper_windows(path)
            elif system == "Darwin":
                return self._set_video_wallpaper_macos(path)
            else:
                return self._set_video_wallpaper_linux(path)
        except Exception as e:
            print(f"Error setting video wallpaper: {e}")
            return False

    def _set_video_wallpaper_windows(self, path: str) -> bool:
        """Set video wallpaper on Windows using mpv."""
        try:
            abs_path = os.path.abspath(path)
            # Use mpv with wallpaper mode
            cmd = [
                'mpv',
                '--loop',
                '--no-audio',
                '--no-osc',
                '--no-osd-bar',
                '--wid=0',  # Render to desktop
                '--geometry=0:0',
                '--autofit=100%x100%',
                abs_path
            ]
            self._current_video_process = subprocess.Popen(
                cmd,
                creationflags=subprocess.CREATE_NO_WINDOW,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            self.config.set('wallpaper', 'current_type', 'video')
            self.config.set('wallpaper', 'video_path', abs_path)
            return True
        except FileNotFoundError:
            print("Error: mpv player not found. Please install mpv first.")
            return False

    def _set_video_wallpaper_macos(self, path: str) -> bool:
        """Set video wallpaper on macOS using mpv."""
        try:
            abs_path = os.path.abspath(path)
            cmd = [
                'mpv',
                '--loop',
                '--no-audio',
                '--no-osc',
                '--no-osd-bar',
                '--geometry=0:0',
                '--autofit=100%x100%',
                '--ontop',
                '--no-input-default-bindings',
                abs_path
            ]
            self._current_video_process = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            self.config.set('wallpaper', 'current_type', 'video')
            self.config.set('wallpaper', 'video_path', abs_path)
            return True
        except FileNotFoundError:
            print("Error: mpv player not found. Please install mpv first.")
            return False

    def _set_video_wallpaper_linux(self, path: str) -> bool:
        """Set video wallpaper on Linux using mpv."""
        try:
            abs_path = os.path.abspath(path)
            cmd = [
                'mpv',
                '--loop',
                '--no-audio',
                '--no-osc',
                '--no-osd-bar',
                '--geometry=0:0',
                '--autofit=100%x100%',
                '--ontop',
                '--no-input-default-bindings',
                abs_path
            ]
            self._current_video_process = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            self.config.set('wallpaper', 'current_type', 'video')
            self.config.set('wallpaper', 'video_path', abs_path)
            return True
        except FileNotFoundError:
            print("Error: mpv player not found. Please install mpv first.")
            return False

    def stop_video_wallpaper(self) -> None:
        """Stop current video wallpaper playback."""
        if self._current_video_process:
            try:
                self._current_video_process.terminate()
                self._current_video_process.wait(timeout=5)
            except (subprocess.TimeoutExpired, ProcessLookupError):
                try:
                    self._current_video_process.kill()
                except ProcessLookupError:
                    pass
            self._current_video_process = None
            self.config.set('wallpaper', 'current_type', 'static')

    def set_random_wallpaper(self) -> Optional[str]:
        """Set a random wallpaper from the collection.

        Returns:
            Path of the selected wallpaper, or None if collection is empty
        """
        paths = self.config.get_wallpaper_paths()
        if not paths:
            return None
        path = random.choice(paths)
        if self.set_static_wallpaper(path):
            self.config.set('wallpaper', 'current_path', path)
            return path
        return None

    def start_slideshow(self, paths: Optional[List[str]] = None,
                         interval: int = 300) -> bool:
        """Start wallpaper slideshow rotation.

        Args:
            paths: List of wallpaper paths. If None, uses collection.
            interval: Interval between changes in seconds

        Returns:
            True if slideshow started
        """
        if paths is None:
            paths = self.config.get_wallpaper_paths()
        if len(paths) < 2:
            print("Need at least 2 wallpapers for slideshow")
            return False

        self._slideshow_paths = paths
        self._slideshow_index = 0
        self.config.set('wallpaper', 'current_type', 'slideshow')
        self.config.set('wallpaper', 'slideshow_interval', interval)

        # Apply first wallpaper
        self._next_slideshow_wallpaper()
        return True

    def _next_slideshow_wallpaper(self) -> None:
        """Advance to next wallpaper in slideshow."""
        if not self._slideshow_paths:
            return
        path = self._slideshow_paths[self._slideshow_index]
        self.set_static_wallpaper(path)
        self._slideshow_index = (self._slideshow_index + 1) % len(
            self._slideshow_paths
        )

    def stop_slideshow(self) -> None:
        """Stop slideshow rotation."""
        self._slideshow_paths = []
        self._slideshow_index = 0
        self.config.set('wallpaper', 'current_type', 'static')

    def get_current_wallpaper_info(self) -> dict:
        """Get current wallpaper state information."""
        return {
            'type': self.config.get('wallpaper', 'current_type'),
            'path': self.config.get('wallpaper', 'current_path'),
            'video_path': self.config.get('wallpaper', 'video_path'),
            'collection_count': len(self.config.get_wallpaper_paths()),
        }
