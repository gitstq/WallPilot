#!/usr/bin/env python3
"""
Main Window - WallPilot's primary GUI window
Provides wallpaper management, online search, slideshow controls, and settings.
"""

import os
import sys
from typing import Optional

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QPushButton, QLabel, QListWidget,
    QListWidgetItem, QFileDialog, QSlider, QSpinBox,
    QComboBox, QCheckBox, QGroupBox, QFormLayout,
    QStatusBar, QMessageBox, QSplitter, QFrame,
    QScrollArea, QLineEdit, QGridLayout, QProgressBar
)
from PyQt6.QtCore import Qt, QTimer, QSize, pyqtSignal
from PyQt6.QtGui import QIcon, QPixmap, QFont, QAction

from src.core.config import WallPilotConfig
from src.core.wallpaper_engine import WallpaperEngine
from src.core.system_monitor import SystemMonitor
from src.core.online_provider import OnlineWallpaperProvider


class WallpaperListWidget(QWidget):
    """Widget displaying the wallpaper collection with thumbnails."""

    wallpaper_selected = pyqtSignal(str)
    wallpaper_double_clicked = pyqtSignal(str)

    def __init__(self, config: WallPilotConfig, parent=None):
        super().__init__(parent)
        self.config = config
        self._setup_ui()
        self.refresh()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)

        # Header
        header = QHBoxLayout()
        self.count_label = QLabel("📁 Collection: 0 wallpapers")
        self.count_label.setStyleSheet("font-weight: bold; font-size: 13px;")
        header.addWidget(self.count_label)

        self.refresh_btn = QPushButton("🔄 Refresh")
        self.refresh_btn.setFixedWidth(80)
        self.refresh_btn.clicked.connect(self.refresh)
        header.addWidget(self.refresh_btn)
        layout.addLayout(header)

        # Wallpaper list with icon view
        self.list_widget = QListWidget()
        self.list_widget.setViewMode(QListWidget.ViewMode.IconMode)
        self.list_widget.setIconSize(QSize(160, 90))
        self.list_widget.setResizeMode(QListWidget.ResizeMode.Adjust)
        self.list_widget.setSpacing(8)
        self.list_widget.setWrapping(True)
        self.list_widget.itemClicked.connect(self._on_item_clicked)
        self.list_widget.itemDoubleClicked.connect(self._on_item_double_clicked)
        layout.addWidget(self.list_widget)

    def refresh(self):
        """Refresh the wallpaper list from collection."""
        self.list_widget.clear()
        paths = self.config.get_wallpaper_paths()

        for path in paths:
            item = QListWidgetItem(os.path.basename(path))
            # Try to load thumbnail
            pixmap = QPixmap(path)
            if not pixmap.isNull():
                # Scale to thumbnail size
                scaled = pixmap.scaled(
                    160, 90,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
                item.setIcon(QIcon(scaled))
            item.setData(Qt.ItemDataRole.UserRole, path)
            item.setToolTip(path)
            self.list_widget.addItem(item)

        self.count_label.setText(f"📁 Collection: {len(paths)} wallpapers")

    def _on_item_clicked(self, item: QListWidgetItem):
        path = item.data(Qt.ItemDataRole.UserRole)
        self.wallpaper_selected.emit(path)

    def _on_item_double_clicked(self, item: QListWidgetItem):
        path = item.data(Qt.ItemDataRole.UserRole)
        self.wallpaper_double_clicked.emit(path)


class OnlineSearchWidget(QWidget):
    """Widget for searching and downloading online wallpapers."""

    wallpaper_downloaded = pyqtSignal(str)

    def __init__(self, config: WallPilotConfig, parent=None):
        super().__init__(parent)
        self.config = config
        self.provider = OnlineWallpaperProvider(config)
        self._results = []
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)

        # Search bar
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search wallpapers (e.g., sunset, mountains, city)")
        self.search_input.returnPressed.connect(self.search)
        search_layout.addWidget(self.search_input)

        self.search_btn = QPushButton("🔎 Search")
        self.search_btn.setFixedWidth(80)
        self.search_btn.clicked.connect(self.search)
        search_layout.addWidget(self.search_btn)
        layout.addLayout(search_layout)

        # Filters
        filter_layout = QHBoxLayout()
        filter_layout.addWidget(QLabel("Category:"))
        self.category_combo = QComboBox()
        categories = self.provider.get_categories()
        for key, label in categories.items():
            self.category_combo.addItem(label, key)
        filter_layout.addWidget(self.category_combo)

        filter_layout.addWidget(QLabel("Resolution:"))
        self.resolution_combo = QComboBox()
        for res in self.provider.get_resolutions():
            self.resolution_combo.addItem(res)
        self.resolution_combo.setCurrentText("1920x1080")
        filter_layout.addWidget(self.resolution_combo)
        layout.addLayout(filter_layout)

        # Results
        self.result_label = QLabel("🌐 Online search results will appear here")
        self.result_label.setStyleSheet("color: gray; font-style: italic;")
        layout.addWidget(self.result_label)

        self.results_list = QListWidget()
        self.results_list.setViewMode(QListWidget.ViewMode.IconMode)
        self.results_list.setIconSize(QSize(160, 90))
        self.results_list.setSpacing(8)
        self.results_list.itemDoubleClicked.connect(self._on_download)
        layout.addWidget(self.results_list)

        # Download button
        dl_layout = QHBoxLayout()
        self.download_btn = QPushButton("📥 Download Selected")
        self.download_btn.clicked.connect(self._download_selected)
        dl_layout.addWidget(self.download_btn)

        self.download_all_btn = QPushButton("📥 Download All Results")
        self.download_all_btn.clicked.connect(self._download_all)
        dl_layout.addWidget(self.download_all_btn)
        layout.addLayout(dl_layout)

    def search(self):
        """Search for wallpapers online."""
        query = self.search_input.text().strip()
        category = self.category_combo.currentData()
        resolution = self.resolution_combo.currentText()

        self.result_label.setText("⏳ Searching...")
        self.results_list.clear()

        results = self.provider.search_wallpapers(
            query=query,
            category=category,
            resolution=resolution,
            count=12
        )

        self._results = results
        if results:
            self.result_label.setText(f"🌐 Found {len(results)} wallpapers")
            for wp in results:
                item = QListWidgetItem(
                    f"#{wp['id']} {wp['resolution']}"
                )
                item.setData(Qt.ItemDataRole.UserRole, wp)
                item.setToolTip(
                    f"ID: {wp['id']}\n"
                    f"Resolution: {wp['resolution']}\n"
                    f"Tags: {', '.join(wp['tags'][:5])}\n"
                    f"Double-click to download"
                )
                self.results_list.addItem(item)
        else:
            self.result_label.setText("❌ No results found. Try different keywords.")

    def _on_download(self, item: QListWidgetItem):
        wp = item.data(Qt.ItemDataRole.UserRole)
        self._download_wallpaper(wp)

    def _download_selected(self):
        item = self.results_list.currentItem()
        if item:
            wp = item.data(Qt.ItemDataRole.UserRole)
            self._download_wallpaper(wp)

    def _download_all(self):
        for wp in self._results:
            self._download_wallpaper(wp)

    def _download_wallpaper(self, wp: dict):
        url = wp.get('url', '')
        if url:
            self.result_label.setText(f"⏳ Downloading #{wp['id']}...")
            path = self.provider.download_wallpaper(url)
            if path:
                self.result_label.setText(f"✅ Downloaded to: {os.path.basename(path)}")
                self.wallpaper_downloaded.emit(path)


class SlideshowWidget(QWidget):
    """Widget for configuring wallpaper slideshow."""

    slideshow_started = pyqtSignal()
    slideshow_stopped = pyqtSignal()

    def __init__(self, config: WallPilotConfig, parent=None):
        super().__init__(parent)
        self.config = config
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)

        # Info
        info = QLabel("🎞️ Wallpaper Slideshow")
        info.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(info)

        desc = QLabel(
            "Automatically rotate through your wallpaper collection\n"
            "at a configurable interval."
        )
        desc.setStyleSheet("color: gray; margin-bottom: 10px;")
        desc.setWordWrap(True)
        layout.addWidget(desc)

        # Interval setting
        interval_group = QGroupBox("⏱️ Interval Settings")
        interval_layout = QFormLayout()

        self.interval_spin = QSpinBox()
        self.interval_spin.setRange(10, 3600)
        self.interval_spin.setValue(
            self.config.get('wallpaper', 'slideshow_interval', 300)
        )
        self.interval_spin.setSuffix(" seconds")
        interval_layout.addRow("Change every:", self.interval_spin)

        # Quick presets
        preset_layout = QHBoxLayout()
        presets = [("1 min", 60), ("5 min", 300), ("15 min", 900), ("30 min", 1800), ("1 hr", 3600)]
        for label, val in presets:
            btn = QPushButton(label)
            btn.setFixedWidth(60)
            btn.clicked.connect(lambda checked, v=val: self.interval_spin.setValue(v))
            preset_layout.addWidget(btn)
        interval_layout.addRow("Presets:", preset_layout)

        interval_group.setLayout(interval_layout)
        layout.addWidget(interval_group)

        # Status
        self.status_label = QLabel("⏸️ Slideshow is stopped")
        self.status_label.setStyleSheet("font-size: 14px; padding: 8px;")
        layout.addWidget(self.status_label)

        # Control buttons
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("▶️ Start Slideshow")
        self.start_btn.setStyleSheet(
            "QPushButton { background-color: #4CAF50; color: white; "
            "padding: 8px 16px; border-radius: 4px; font-weight: bold; }"
        )
        self.start_btn.clicked.connect(self._start)

        self.stop_btn = QPushButton("⏹️ Stop Slideshow")
        self.stop_btn.setEnabled(False)
        self.stop_btn.setStyleSheet(
            "QPushButton { background-color: #f44336; color: white; "
            "padding: 8px 16px; border-radius: 4px; font-weight: bold; }"
        )
        self.stop_btn.clicked.connect(self._stop)

        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        layout.addLayout(btn_layout)

    def _start(self):
        interval = self.interval_spin.value()
        self.config.set('wallpaper', 'slideshow_interval', interval)
        self.status_label.setText(f"▶️ Slideshow running (every {interval}s)")
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.slideshow_started.emit()

    def _stop(self):
        self.status_label.setText("⏸️ Slideshow is stopped")
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.slideshow_stopped.emit()


class MonitorWidget(QWidget):
    """Widget for system monitor display and settings."""

    def __init__(self, config: WallPilotConfig, parent=None):
        super().__init__(parent)
        self.config = config
        self.monitor = SystemMonitor(
            self.config.get('monitor', 'update_interval', 2.0)
        )
        self._setup_ui()

        # Update timer
        self._timer = QTimer()
        self._timer.timeout.connect(self._update_display)
        self._timer.start(2000)

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)

        # Title
        title = QLabel("📊 System Monitor")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        desc = QLabel(
            "Real-time CPU and RAM monitoring with animated tray icon.\n"
            "Animation speed adapts to CPU usage automatically."
        )
        desc.setStyleSheet("color: gray; margin-bottom: 10px;")
        desc.setWordWrap(True)
        layout.addWidget(desc)

        # CPU Display
        cpu_group = QGroupBox("🖥️ CPU Usage")
        cpu_layout = QVBoxLayout()
        self.cpu_label = QLabel("0.0%")
        self.cpu_label.setFont(QFont("Monospace", 24, QFont.Weight.Bold))
        self.cpu_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cpu_layout.addWidget(self.cpu_label)

        self.cpu_bar = QProgressBar()
        self.cpu_bar.setRange(0, 100)
        self.cpu_bar.setValue(0)
        self.cpu_bar.setTextVisible(False)
        self.cpu_bar.setFixedHeight(20)
        cpu_layout.addWidget(self.cpu_bar)
        cpu_group.setLayout(cpu_layout)
        layout.addWidget(cpu_group)

        # RAM Display
        ram_group = QGroupBox("💾 RAM Usage")
        ram_layout = QVBoxLayout()
        self.ram_label = QLabel("0.0%")
        self.ram_label.setFont(QFont("Monospace", 24, QFont.Weight.Bold))
        self.ram_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ram_layout.addWidget(self.ram_label)

        self.ram_detail = QLabel("0.0 / 0.0 GB")
        self.ram_detail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ram_detail.setStyleSheet("color: gray;")
        ram_layout.addWidget(self.ram_detail)

        self.ram_bar = QProgressBar()
        self.ram_bar.setRange(0, 100)
        self.ram_bar.setValue(0)
        self.ram_bar.setTextVisible(False)
        self.ram_bar.setFixedHeight(20)
        ram_layout.addWidget(self.ram_bar)
        ram_group.setLayout(ram_layout)
        layout.addWidget(ram_group)

        # Settings
        settings_group = QGroupBox("⚙️ Monitor Settings")
        settings_layout = QFormLayout()

        self.enabled_check = QCheckBox("Enable tray animation")
        self.enabled_check.setChecked(
            self.config.get('monitor', 'enabled', True)
        )
        settings_layout.addRow(self.enabled_check)

        self.speed_combo = QComboBox()
        self.speed_combo.addItems(["Auto (CPU-based)", "Slow", "Normal", "Fast"])
        current_speed = self.config.get('monitor', 'animation_speed', 'auto')
        speed_map = {"auto": 0, "slow": 1, "normal": 2, "fast": 3}
        self.speed_combo.setCurrentIndex(speed_map.get(current_speed, 0))
        settings_layout.addRow("Animation speed:", self.speed_combo)

        self.show_cpu_check = QCheckBox("Show CPU in tooltip")
        self.show_cpu_check.setChecked(
            self.config.get('monitor', 'show_cpu', True)
        )
        settings_layout.addRow(self.show_cpu_check)

        self.show_ram_check = QCheckBox("Show RAM in tooltip")
        self.show_ram_check.setChecked(
            self.config.get('monitor', 'show_ram', True)
        )
        settings_layout.addRow(self.show_ram_check)

        settings_group.setLayout(settings_layout)
        layout.addWidget(settings_group)

        # Save button
        save_btn = QPushButton("💾 Save Monitor Settings")
        save_btn.clicked.connect(self._save_settings)
        layout.addWidget(save_btn)

    def _update_display(self):
        """Update monitor display with current values."""
        cpu = self.monitor.cpu_percent
        ram = self.monitor.ram_percent

        # Update CPU
        self.cpu_label.setText(f"{cpu:.1f}%")
        self.cpu_bar.setValue(int(cpu))
        cpu_color = self.monitor.get_color_for_usage(cpu)
        colors = {
            "green": "#4CAF50", "yellow": "#FFC107",
            "orange": "#FF9800", "red": "#f44336"
        }
        self.cpu_bar.setStyleSheet(
            f"QProgressBar::chunk {{ background-color: {colors.get(cpu_color, '#4CAF50')}; "
            f"border-radius: 3px; }}"
        )

        # Update RAM
        self.ram_label.setText(f"{ram:.1f}%")
        self.ram_bar.setValue(int(ram))
        ram_color = self.monitor.get_color_for_usage(ram)
        self.ram_bar.setStyleSheet(
            f"QProgressBar::chunk {{ background-color: {colors.get(ram_color, '#4CAF50')}; "
            f"border-radius: 3px; }}"
        )
        self.ram_detail.setText(
            f"{self.monitor.ram_used_gb:.1f} / {self.monitor.ram_total_gb:.1f} GB"
        )

    def _save_settings(self):
        speed_map = {0: "auto", 1: "slow", 2: "normal", 3: "fast"}
        self.config.set('monitor', 'enabled', self.enabled_check.isChecked())
        self.config.set('monitor', 'animation_speed',
                        speed_map.get(self.speed_combo.currentIndex(), 'auto'))
        self.config.set('monitor', 'show_cpu', self.show_cpu_check.isChecked())
        self.config.set('monitor', 'show_ram', self.show_ram_check.isChecked())


class MainWindow(QMainWindow):
    """WallPilot main application window."""

    def __init__(self, config: WallPilotConfig, parent=None):
        super().__init__(parent)
        self.config = config
        self.engine = WallpaperEngine(config)
        self.monitor = SystemMonitor(
            config.get('monitor', 'update_interval', 2.0)
        )

        self.setWindowTitle(f"WallPilot v{config.version}")
        self.setMinimumSize(900, 650)
        self._setup_ui()
        self._setup_tray()
        self._setup_timers()

    def _setup_ui(self):
        """Build the main UI layout."""
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(8, 8, 8, 8)

        # Header
        header = QHBoxLayout()
        title = QLabel("🚀 WallPilot")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        header.addWidget(title)

        subtitle = QLabel(
            "Lightweight Dynamic Wallpaper & Desktop Beautification Engine"
        )
        subtitle.setStyleSheet("color: gray; font-size: 12px;")
        header.addWidget(subtitle)
        header.addStretch()

        # Quick actions
        self.random_btn = QPushButton("🎲 Random")
        self.random_btn.setFixedWidth(80)
        self.random_btn.setToolTip("Set a random wallpaper from collection")
        self.random_btn.clicked.connect(self._set_random)
        header.addWidget(self.random_btn)

        self.add_btn = QPushButton("➕ Add")
        self.add_btn.setFixedWidth(60)
        self.add_btn.setToolTip("Add images to your collection")
        self.add_btn.clicked.connect(self._add_wallpapers)
        header.addWidget(self.add_btn)

        main_layout.addLayout(header)

        # Tab widget
        self.tabs = QTabWidget()

        # Tab 1: Collection
        self.collection_widget = WallpaperListWidget(self.config)
        self.collection_widget.wallpaper_double_clicked.connect(self._apply_wallpaper)
        scroll1 = QScrollArea()
        scroll1.setWidget(self.collection_widget)
        scroll1.setWidgetResizable(True)
        self.tabs.addTab(scroll1, "📁 Collection")

        # Tab 2: Online Search
        self.online_widget = OnlineSearchWidget(self.config)
        self.online_widget.wallpaper_downloaded.connect(self._on_downloaded)
        scroll2 = QScrollArea()
        scroll2.setWidget(self.online_widget)
        scroll2.setWidgetResizable(True)
        self.tabs.addTab(scroll2, "🌐 Online")

        # Tab 3: Slideshow
        self.slideshow_widget = SlideshowWidget(self.config)
        self.slideshow_widget.slideshow_started.connect(self._start_slideshow)
        self.slideshow_widget.slideshow_stopped.connect(self._stop_slideshow)
        scroll3 = QScrollArea()
        scroll3.setWidget(self.slideshow_widget)
        scroll3.setWidgetResizable(True)
        self.tabs.addTab(scroll3, "🎞️ Slideshow")

        # Tab 4: Monitor
        self.monitor_widget = MonitorWidget(self.config)
        scroll4 = QScrollArea()
        scroll4.setWidget(self.monitor_widget)
        scroll4.setWidgetResizable(True)
        self.tabs.addTab(scroll4, "📊 Monitor")

        main_layout.addWidget(self.tabs)

        # Status bar
        self.statusBar().showMessage("Ready | WallPilot v" + self.config.version)

    def _setup_tray(self):
        """Setup system tray icon and menu."""
        from PyQt6.QtWidgets import QSystemTrayIcon, QMenu

        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setToolTip("WallPilot - Dynamic Wallpaper Engine")

        # Create tray menu
        tray_menu = QMenu()

        show_action = tray_menu.addAction("👁️ Show Window")
        show_action.triggered.connect(self.show)

        tray_menu.addSeparator()

        next_action = tray_menu.addAction("⏭️ Next Wallpaper")
        next_action.triggered.connect(self._set_random)

        random_action = tray_menu.addAction("🎲 Random Wallpaper")
        random_action.triggered.connect(self._set_random)

        tray_menu.addSeparator()

        monitor_action = tray_menu.addAction("📊 Toggle Monitor")
        monitor_action.triggered.connect(self._toggle_monitor)

        tray_menu.addSeparator()

        quit_action = tray_menu.addAction("❌ Quit")
        quit_action.triggered.connect(self._quit)

        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.activated.connect(self._tray_activated)

        # Try to set a default icon
        try:
            from PyQt6.QtGui import QPixmap, QPainter, QColor, QFont
            pixmap = QPixmap(64, 64)
            pixmap.fill(QColor(0, 0, 0, 0))
            painter = QPainter(pixmap)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            # Draw a simple rocket icon
            painter.setBrush(QColor("#4A90D9"))
            painter.drawEllipse(10, 10, 44, 44)
            painter.setPen(QColor("white"))
            painter.setFont(QFont("Arial", 28, QFont.Weight.Bold))
            painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "W")
            painter.end()
            self.tray_icon.setIcon(QIcon(pixmap))
        except Exception:
            pass

        self.tray_icon.show()

    def _setup_timers(self):
        """Setup background timers."""
        # Slideshow timer
        self._slideshow_timer = QTimer()
        self._slideshow_timer.timeout.connect(self._slideshow_tick)

        # Tray icon update timer
        self._tray_timer = QTimer()
        self._tray_timer.timeout.connect(self._update_tray)
        self._tray_timer.start(2000)

    def _update_tray(self):
        """Update tray icon tooltip with system info."""
        if self.config.get('monitor', 'enabled', True):
            tooltip = self.monitor.get_status_text()
            self.tray_icon.setToolTip(tooltip)

    def _tray_activated(self, reason):
        """Handle tray icon activation."""
        from PyQt6.QtWidgets import QSystemTrayIcon
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.show()
            self.activateWindow()

    def _set_random(self):
        """Set a random wallpaper."""
        path = self.engine.set_random_wallpaper()
        if path:
            self.statusBar().showMessage(f"✅ Random wallpaper: {os.path.basename(path)}")
        else:
            self.statusBar().showMessage("❌ No wallpapers in collection. Add some first!")

    def _apply_wallpaper(self, path: str):
        """Apply selected wallpaper."""
        if self.engine.set_static_wallpaper(path):
            self.config.set('wallpaper', 'current_path', path)
            self.statusBar().showMessage(f"✅ Wallpaper set: {os.path.basename(path)}")
        else:
            QMessageBox.warning(self, "Error", f"Failed to set wallpaper:\n{path}")

    def _add_wallpapers(self):
        """Open file dialog to add wallpapers."""
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Wallpapers",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp *.gif *.webp);;All Files (*)"
        )
        added = 0
        for f in files:
            if self.config.add_wallpaper(f):
                added += 1
        if added:
            self.collection_widget.refresh()
            self.statusBar().showMessage(f"✅ Added {added} wallpapers to collection")

    def _on_downloaded(self, path: str):
        """Handle downloaded wallpaper."""
        self.collection_widget.refresh()
        self.statusBar().showMessage(f"✅ Downloaded: {os.path.basename(path)}")

    def _start_slideshow(self):
        """Start wallpaper slideshow."""
        interval = self.slideshow_widget.interval_spin.value()
        if self.engine.start_slideshow(interval=interval):
            self._slideshow_timer.start(interval * 1000)
            self.statusBar().showMessage(
                f"🎞️ Slideshow started (every {interval}s)"
            )

    def _stop_slideshow(self):
        """Stop wallpaper slideshow."""
        self.engine.stop_slideshow()
        self._slideshow_timer.stop()
        self.statusBar().showMessage("⏸️ Slideshow stopped")

    def _slideshow_tick(self):
        """Handle slideshow timer tick."""
        self.engine._next_slideshow_wallpaper()

    def _toggle_monitor(self):
        """Toggle system monitor on/off."""
        current = self.config.get('monitor', 'enabled', True)
        self.config.set('monitor', 'enabled', not current)
        state = "enabled" if not current else "disabled"
        self.statusBar().showMessage(f"📊 Monitor {state}")

    def _quit(self):
        """Quit application cleanly."""
        self.engine.stop_video_wallpaper()
        self.engine.stop_slideshow()
        self.tray_icon.hide()
        QApplication.instance().quit()

    def closeEvent(self, event):
        """Handle window close - minimize to tray."""
        if self.config.get('general', 'minimize_to_tray', True):
            event.ignore()
            self.hide()
            self.tray_icon.showMessage(
                "WallPilot",
                "🚀 WallPilot is running in the system tray.\n"
                "Double-click to restore.",
                QSystemTrayIcon.MessageIcon.Information,
                2000
            )
        else:
            self._quit()
