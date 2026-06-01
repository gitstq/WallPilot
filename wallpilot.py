#!/usr/bin/env python3
"""
WallPilot - Lightweight Cross-Platform Dynamic Wallpaper & Desktop Beautification Engine

Usage:
    wallpilot              Launch WallPilot GUI
    wallpilot --set <path> Set wallpaper directly from CLI
    wallpilot --video <path> Set video as live wallpaper
    wallpilot --random     Set random wallpaper from collection
    wallpilot --monitor     Show system monitor in tray
    wallpilot --version     Show version info
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))


def main():
    """Main entry point for WallPilot."""
    from src.core.config import WallPilotConfig
    from src.core.wallpaper_engine import WallpaperEngine
    from src.ui.main_window import MainWindow
    from PyQt6.QtWidgets import QApplication
    from PyQt6.QtGui import QIcon

    # Parse CLI arguments
    args = sys.argv[1:]
    config = WallPilotConfig()

    if '--version' in args:
        print(f"WallPilot v{config.version}")
        return 0

    if '--help' in args or '-h' in args:
        print(__doc__)
        return 0

    # Create Qt Application
    app = QApplication(sys.argv)
    app.setApplicationName("WallPilot")
    app.setApplicationVersion(config.version)
    app.setQuitOnLastWindowClosed(False)  # Keep running in tray

    # Handle CLI-only modes
    if '--set' in args:
        idx = args.index('--set') + 1
        if idx < len(args):
            engine = WallpaperEngine(config)
            engine.set_static_wallpaper(args[idx])
            print(f"Wallpaper set to: {args[idx]}")
            return 0
        else:
            print("Error: --set requires a file path")
            return 1

    if '--video' in args:
        idx = args.index('--video') + 1
        if idx < len(args):
            engine = WallpaperEngine(config)
            engine.set_video_wallpaper(args[idx])
            print(f"Video wallpaper set to: {args[idx]}")
            return 0
        else:
            print("Error: --video requires a file path")
            return 1

    if '--random' in args:
        engine = WallpaperEngine(config)
        path = engine.set_random_wallpaper()
        if path:
            print(f"Random wallpaper set to: {path}")
        else:
            print("No wallpapers found in collection")
            return 1
        return 0

    # Launch full GUI with tray
    window = MainWindow(config)
    window.show()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()
