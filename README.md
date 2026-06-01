<p align="center">
  <img src="https://img.shields.io/badge/Version-1.0.0-blue?style=for-the-badge" alt="Version"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"/>
  <img src="https://img.shields.io/badge/Python-3.9+-yellow?style=for-the-badge" alt="Python"/>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge" alt="Platform"/>
</p>

<p align="center">
  <b>🇨🇳 简体中文</b> ·
  <a href="#繁體中文">🇹🇼 繁體中文</a> ·
  <a href="#english">🇺🇸 English</a>
</p>

---

# 🚀 WallPilot

> 轻量级跨平台动态壁纸与桌面美化引擎

---

## 🎉 项目介绍

**WallPilot** 是一款轻量级的跨平台桌面壁纸管理工具，旨在为用户提供优雅、高效的壁纸管理体验。不同于市面上臃肿的壁纸软件（如 Wallpaper Engine），WallPilot 采用纯 Python 实现，内存占用极低，启动迅速。

### 🔥 解决的痛点

- ❌ 现有壁纸工具体积庞大、内存占用高
- ❌ 缺少统一的壁纸管理、在线搜索、轮播、系统监控一体化方案
- ❌ 商业软件收费昂贵、功能臃肿
- ❌ 缺少轻量级的系统托盘监控动画

### ✨ 自研差异化亮点

- 🪶 **极致轻量** — 纯 Python 实现，无需 Electron/Node.js，内存占用 < 50MB
- 🎨 **多源壁纸** — 支持本地图片、视频动态壁纸、在线搜索下载
- 🖼️ **在线搜索** — 内置 Wallhaven API，支持关键词搜索、分类筛选、分辨率过滤
- 🎞️ **智能轮播** — 可配置间隔的壁纸自动轮播，支持 1 分钟到 1 小时
- 📊 **系统监控** — 类似 RunCat 的托盘动画，CPU/RAM 实时监控，动画速度随负载自适应
- 🖥️ **跨平台** — 完美支持 Windows、macOS、Linux（GNOME/KDE/XFCE）
- 🎛️ **系统托盘** — 最小化到托盘运行，双击恢复窗口，快捷键控制

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📁 **壁纸收藏管理** | 本地壁纸收藏、缩略图预览、一键应用 |
| 🌐 **在线壁纸搜索** | Wallhaven API 集成，支持分类/分辨率/关键词搜索 |
| 🎬 **视频动态壁纸** | 通过 mpv 播放器实现视频壁纸（需安装 mpv） |
| 🎞️ **自动轮播** | 可配置间隔的壁纸自动切换，支持多种预设 |
| 📊 **系统监控动画** | CPU/RAM 实时监控，托盘图标颜色随负载变化 |
| ⌨️ **快捷键支持** | 自定义快捷键控制壁纸切换、轮播暂停等 |
| 🖥️ **多桌面环境** | 支持 Windows、macOS、GNOME、KDE、XFCE |
| ⚙️ **持久化配置** | JSON 格式配置文件，跨会话保持设置 |

---

## 🚀 快速开始

### 环境要求

- **Python**: 3.9 或更高版本
- **操作系统**: Windows 10+ / macOS 10.15+ / Linux（GNOME/KDE/XFCE）
- **可选依赖**: mpv（视频壁纸功能）

### 安装步骤

```bash
# 1. 克隆仓库
git clone https://github.com/gitstq/WallPilot.git
cd WallPilot

# 2. 安装依赖
pip install PyQt6 psutil

# 3. 启动应用
python wallpilot.py
```

### CLI 快速使用

```bash
# 直接设置壁纸
python wallpilot.py --set /path/to/wallpaper.jpg

# 设置视频壁纸（需安装 mpv）
python wallpilot.py --video /path/to/video.mp4

# 随机壁纸
python wallpilot.py --random

# 查看版本
python wallpilot.py --version

# 查看帮助
python wallpilot.py --help
```

---

## 📖 详细使用指南

### 📁 壁纸收藏管理

1. 启动 WallPilot 后，点击 **「📁 Collection」** 标签页
2. 点击 **「➕ Add」** 按钮添加本地图片到收藏
3. **双击** 任意壁纸即可立即应用
4. 点击 **「🎲 Random」** 按钮随机切换壁纸

### 🌐 在线壁纸搜索

1. 切换到 **「🌐 Online」** 标签页
2. 输入关键词（如 `sunset`、`mountains`、`city`）
3. 选择分类和分辨率
4. 点击 **「🔎 Search」** 搜索
5. **双击** 结果下载并添加到收藏

### 🎞️ 壁纸轮播

1. 切换到 **「🎞️ Slideshow」** 标签页
2. 设置切换间隔（支持 10 秒到 1 小时）
3. 使用快速预设（1分钟/5分钟/15分钟/30分钟/1小时）
4. 点击 **「▶️ Start Slideshow」** 开始轮播

### 📊 系统监控

1. 切换到 **「📊 Monitor」** 标签页
2. 查看实时 CPU 和 RAM 使用率
3. 配置动画速度（自动/慢/正常/快）
4. 托盘图标颜色指示：🟢 <30% / 🟡 <60% / 🟠 <85% / 🔴 ≥85%

### ⌨️ 快捷键

| 快捷键 | 功能 |
|--------|------|
| `Ctrl+Alt+N` | 切换到下一张壁纸 |
| `Ctrl+Alt+P` | 暂停/恢复轮播 |
| `Ctrl+Alt+M` | 开关系统监控 |
| `Ctrl+Alt+W` | 显示主窗口 |

---

## 💡 设计思路与迭代规划

### 设计理念

WallPilot 的核心理念是 **「轻量即正义」**。我们相信壁纸管理工具应该是轻量、快速、不干扰用户工作的。因此选择了纯 Python + PyQt6 的技术栈，避免了 Electron 带来的巨大内存开销。

### 技术选型

| 组件 | 选型 | 原因 |
|------|------|------|
| GUI 框架 | PyQt6 | 成熟稳定、跨平台、原生外观 |
| 系统监控 | psutil | 跨平台系统信息获取标准库 |
| 视频播放 | mpv | 轻量高性能、支持多种格式 |
| 在线壁纸 | Wallhaven API | 免费高质量壁纸源 |

### 后续迭代计划

- [ ] 🎨 壁纸模糊/色调调整滤镜
- [ ] 🌅 根据时间自动切换壁纸（日出/日落）
- [ ] 📱 多显示器独立壁纸支持
- [ ] 🔔 壁纸订阅推送（每日精选）
- [ ] 🎭 AI 壁纸生成集成
- [ ] 📦 单文件可执行打包（PyInstaller）

---

## 📦 打包与部署指南

### 使用 PyInstaller 打包

```bash
# 安装 PyInstaller
pip install pyinstaller

# 打包为单文件可执行
pyinstaller --onefile --windowed --name WallPilot wallpilot.py

# 打包产物在 dist/ 目录下
# Windows: dist/WallPilot.exe
# macOS: dist/WallPilot
# Linux: dist/WallPilot
```

### 视频壁纸依赖

如需使用视频壁纸功能，请安装 [mpv](https://mpv.io/) 播放器：

```bash
# macOS
brew install mpv

# Ubuntu/Debian
sudo apt install mpv

# Windows
# 从 https://mpv.io/installation/ 下载安装
```

---

## 🤝 贡献指南

欢迎贡献代码！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

### 提交规范

```
feat: 新增功能
fix: 修复问题
docs: 文档更新
refactor: 代码重构
test: 测试相关
```

### 反馈渠道

- 🐛 [提交 Issue](https://github.com/gitstq/WallPilot/issues)
- 💡 [功能建议](https://github.com/gitstq/WallPilot/issues)

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

<p align="center">
  Made with ❤️ by WallPilot Contributors
</p>

---

## 繁體中文

<p align="center">
  <img src="https://img.shields.io/badge/版本-1.0.0-blue?style=for-the-badge" alt="版本"/>
  <img src="https://img.shields.io/badge/授權-MIT-green?style=for-the-badge" alt="授權"/>
  <img src="https://img.shields.io/badge/Python-3.9+-yellow?style=for-the-badge" alt="Python"/>
  <img src="https://img.shields.io/badge/平台-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge" alt="平台"/>
</p>

# 🚀 WallPilot

> 輕量級跨平台動態桌布與桌面美化引擎

---

## 🎉 專案介紹

**WallPilot** 是一款輕量級的跨平台桌面桌布管理工具，旨在為使用者提供優雅、高效的桌布管理體驗。不同於市面上臃腫的桌布軟體（如 Wallpaper Engine），WallPilot 採用純 Python 實現，記憶體佔用極低，啟動迅速。

### 🔥 解決的痛點

- ❌ 現有桌布工具體積龐大、記憶體佔用高
- ❌ 缺少統一的桌布管理、線上搜尋、輪播、系統監控一體化方案
- ❌ 商業軟體收費昂貴、功能臃腫
- ❌ 缺少輕量級的系統托盤監控動畫

### ✨ 自研差異化亮點

- 🪶 **極致輕量** — 純 Python 實現，無需 Electron/Node.js，記憶體佔用 < 50MB
- 🎨 **多源桌布** — 支援本地圖片、影片動態桌布、線上搜尋下載
- 🖼️ **線上搜尋** — 內建 Wallhaven API，支援關鍵字搜尋、分類篩選、解析度過濾
- 🎞️ **智慧輪播** — 可配置間隔的桌布自動輪播，支援 1 分鐘到 1 小時
- 📊 **系統監控** — 類似 RunCat 的托盤動畫，CPU/RAM 即時監控，動畫速度隨負載自適應
- 🖥️ **跨平台** — 完美支援 Windows、macOS、Linux（GNOME/KDE/XFCE）
- 🎛️ **系統托盤** — 最小化到托盤運行，雙擊恢復視窗，快捷鍵控制

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📁 **桌布收藏管理** | 本地桌布收藏、縮圖預覽、一鍵應用 |
| 🌐 **線上桌布搜尋** | Wallhaven API 整合，支援分類/解析度/關鍵字搜尋 |
| 🎬 **影片動態桌布** | 透過 mpv 播放器實現影片桌布（需安裝 mpv） |
| 🎞️ **自動輪播** | 可配置間隔的桌布自動切換，支援多種預設 |
| 📊 **系統監控動畫** | CPU/RAM 即時監控，托盤圖示顏色隨負載變化 |
| ⌨️ **快捷鍵支援** | 自訂快捷鍵控制桌布切換、輪播暫停等 |
| 🖥️ **多桌面環境** | 支援 Windows、macOS、GNOME、KDE、XFCE |
| ⚙️ **持久化配置** | JSON 格式配置檔案，跨會話保持設定 |

---

## 🚀 快速開始

### 環境要求

- **Python**: 3.9 或更高版本
- **作業系統**: Windows 10+ / macOS 10.15+ / Linux（GNOME/KDE/XFCE）
- **可選依賴**: mpv（影片桌布功能）

### 安裝步驟

```bash
# 1. 克隆倉庫
git clone https://github.com/gitstq/WallPilot.git
cd WallPilot

# 2. 安裝依賴
pip install PyQt6 psutil

# 3. 啟動應用
python wallpilot.py
```

### CLI 快速使用

```bash
# 直接設定桌布
python wallpilot.py --set /path/to/wallpaper.jpg

# 設定影片桌布（需安裝 mpv）
python wallpilot.py --video /path/to/video.mp4

# 隨機桌布
python wallpilot.py --random

# 查看版本
python wallpilot.py --version
```

---

## 📖 詳細使用指南

### 📁 桌布收藏管理

1. 啟動 WallPilot 後，點擊 **「📁 Collection」** 標籤頁
2. 點擊 **「➕ Add」** 按鈕新增本地圖片到收藏
3. **雙擊** 任意桌布即可立即套用
4. 點擊 **「🎲 Random」** 按鈕隨機切換桌布

### 🌐 線上桌布搜尋

1. 切換到 **「🌐 Online」** 標籤頁
2. 輸入關鍵字（如 `sunset`、`mountains`、`city`）
3. 選擇分類和解析度
4. 點擊 **「🔎 Search」** 搜尋
5. **雙擊** 結果下載並新增到收藏

### 🎞️ 桌布輪播

1. 切換到 **「🎞️ Slideshow」** 標籤頁
2. 設定切換間隔（支援 10 秒到 1 小時）
3. 使用快速預設（1分鐘/5分鐘/15分鐘/30分鐘/1小時）
4. 點擊 **「▶️ Start Slideshow」** 開始輪播

### 📊 系統監控

1. 切換到 **「📊 Monitor」** 標籤頁
2. 查看即時 CPU 和 RAM 使用率
3. 配置動畫速度（自動/慢/正常/快）
4. 托盤圖示顏色指示：🟢 <30% / 🟡 <60% / 🟠 <85% / 🔴 ≥85%

---

## 💡 設計思路與迭代規劃

### 設計理念

WallPilot 的核心理念是 **「輕量即正義」**。我們相信桌布管理工具應該是輕量、快速、不干擾使用者工作的。因此選擇了純 Python + PyQt6 的技術棧，避免了 Electron 帶來的巨大記憶體開銷。

### 後續迭代計畫

- [ ] 🎨 桌布模糊/色調調整濾鏡
- [ ] 🌅 根據時間自動切換桌布（日出/日落）
- [ ] 📱 多顯示器獨立桌布支援
- [ ] 🔔 桌布訂閱推播（每日精選）
- [ ] 🎭 AI 桌布生成整合
- [ ] 📦 單檔案可執行打包（PyInstaller）

---

## 📦 打包與部署指南

### 使用 PyInstaller 打包

```bash
# 安裝 PyInstaller
pip install pyinstaller

# 打包為單檔案可執行
pyinstaller --onefile --windowed --name WallPilot wallpilot.py

# 打包產物在 dist/ 目錄下
```

### 影片桌布依賴

如需使用影片桌布功能，請安裝 [mpv](https://mpv.io/) 播放器。

---

## 🤝 貢獻指南

歡迎貢獻程式碼！請閱讀 [CONTRIBUTING.md](CONTRIBUTING.md) 了解詳情。

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

<p align="center">
  Made with ❤️ by WallPilot Contributors
</p>

---

## English

<p align="center">
  <img src="https://img.shields.io/badge/Version-1.0.0-blue?style=for-the-badge" alt="Version"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"/>
  <img src="https://img.shields.io/badge/Python-3.9+-yellow?style=for-the-badge" alt="Python"/>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge" alt="Platform"/>
</p>

# 🚀 WallPilot

> A Lightweight Cross-Platform Dynamic Wallpaper & Desktop Beautification Engine

---

## 🎉 About

**WallPilot** is a lightweight cross-platform desktop wallpaper management tool designed to provide an elegant and efficient wallpaper management experience. Unlike bloated wallpaper software (like Wallpaper Engine), WallPilot is built with pure Python, resulting in minimal memory usage and fast startup times.

### 🔥 Problems We Solve

- ❌ Existing wallpaper tools are bloated with high memory usage
- ❌ No unified solution for wallpaper management, online search, slideshow, and system monitoring
- ❌ Commercial software is expensive and feature-heavy
- ❌ Lack of lightweight system tray monitoring animations

### ✨ Key Differentiators

- 🪶 **Ultra Lightweight** — Pure Python implementation, no Electron/Node.js, < 50MB memory
- 🎨 **Multi-Source Wallpapers** — Local images, video live wallpapers, online search & download
- 🖼️ **Online Search** — Built-in Wallhaven API with keyword search, category filters, resolution filtering
- 🎞️ **Smart Slideshow** — Configurable interval wallpaper rotation, from 1 minute to 1 hour
- 📊 **System Monitor** — RunCat-style tray animation with real-time CPU/RAM monitoring
- 🖥️ **Cross-Platform** — Full support for Windows, macOS, Linux (GNOME/KDE/XFCE)
- 🎛️ **System Tray** — Minimize to tray, double-click to restore, hotkey controls

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📁 **Wallpaper Collection** | Local wallpaper management with thumbnails and one-click apply |
| 🌐 **Online Search** | Wallhaven API integration with category/resolution/keyword search |
| 🎬 **Video Wallpapers** | Live video wallpapers via mpv player (mpv required) |
| 🎞️ **Auto Slideshow** | Configurable interval wallpaper rotation with presets |
| 📊 **System Monitor** | Real-time CPU/RAM monitoring with color-coded tray icon |
| ⌨️ **Hotkey Support** | Customizable hotkeys for wallpaper switching, slideshow control |
| 🖥️ **Multi-DE Support** | Windows, macOS, GNOME, KDE, XFCE |
| ⚙️ **Persistent Config** | JSON configuration file, settings persist across sessions |

---

## 🚀 Quick Start

### Requirements

- **Python**: 3.9 or higher
- **OS**: Windows 10+ / macOS 10.15+ / Linux (GNOME/KDE/XFCE)
- **Optional**: mpv (for video wallpaper feature)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/gitstq/WallPilot.git
cd WallPilot

# 2. Install dependencies
pip install PyQt6 psutil

# 3. Launch the application
python wallpilot.py
```

### CLI Usage

```bash
# Set wallpaper directly
python wallpilot.py --set /path/to/wallpaper.jpg

# Set video wallpaper (requires mpv)
python wallpilot.py --video /path/to/video.mp4

# Random wallpaper
python wallpilot.py --random

# Show version
python wallpilot.py --version

# Show help
python wallpilot.py --help
```

---

## 📖 Detailed Guide

### 📁 Wallpaper Collection

1. Launch WallPilot and go to the **「📁 Collection」** tab
2. Click **「➕ Add」** to add local images to your collection
3. **Double-click** any wallpaper to apply it immediately
4. Click **「🎲 Random」** to switch to a random wallpaper

### 🌐 Online Search

1. Switch to the **「🌐 Online」** tab
2. Enter keywords (e.g., `sunset`, `mountains`, `city`)
3. Select category and resolution
4. Click **「🔎 Search」** to search
5. **Double-click** a result to download and add to collection

### 🎞️ Slideshow

1. Switch to the **「🎞️ Slideshow」** tab
2. Set the change interval (10 seconds to 1 hour)
3. Use quick presets (1min/5min/15min/30min/1hr)
4. Click **「▶️ Start Slideshow」** to begin

### 📊 System Monitor

1. Switch to the **「📊 Monitor」** tab
2. View real-time CPU and RAM usage
3. Configure animation speed (Auto/Slow/Normal/Fast)
4. Tray icon colors: 🟢 <30% / 🟡 <60% / 🟠 <85% / 🔴 ≥85%

### ⌨️ Hotkeys

| Hotkey | Action |
|--------|--------|
| `Ctrl+Alt+N` | Next wallpaper |
| `Ctrl+Alt+P` | Pause/resume slideshow |
| `Ctrl+Alt+M` | Toggle system monitor |
| `Ctrl+Alt+W` | Show main window |

---

## 💡 Design Philosophy & Roadmap

### Philosophy

WallPilot's core philosophy is **"Lightweight is Right"**. We believe wallpaper management tools should be lightweight, fast, and non-intrusive. That's why we chose pure Python + PyQt6, avoiding the massive memory overhead of Electron.

### Tech Stack

| Component | Choice | Reason |
|-----------|--------|--------|
| GUI Framework | PyQt6 | Mature, stable, cross-platform, native look |
| System Monitoring | psutil | Standard cross-platform system info library |
| Video Playback | mpv | Lightweight, high-performance, multi-format |
| Online Wallpapers | Wallhaven API | Free, high-quality wallpaper source |

### Roadmap

- [ ] 🎨 Wallpaper blur/tint adjustment filters
- [ ] 🌅 Time-based automatic wallpaper switching (sunrise/sunset)
- [ ] 📱 Multi-monitor independent wallpaper support
- [ ] 🔔 Wallpaper subscription push (daily picks)
- [ ] 🎭 AI wallpaper generation integration
- [ ] 📦 Single-file executable packaging (PyInstaller)

---

## 📦 Build & Deploy

### PyInstaller Packaging

```bash
# Install PyInstaller
pip install pyinstaller

# Build single-file executable
pyinstaller --onefile --windowed --name WallPilot wallpilot.py

# Output in dist/ directory
# Windows: dist/WallPilot.exe
# macOS: dist/WallPilot
# Linux: dist/WallPilot
```

### Video Wallpaper Dependency

For video wallpaper support, install [mpv](https://mpv.io/):

```bash
# macOS
brew install mpv

# Ubuntu/Debian
sudo apt install mpv

# Windows
# Download from https://mpv.io/installation/
```

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### Commit Convention

```
feat: new feature
fix: bug fix
docs: documentation update
refactor: code refactoring
test: test related
```

### Feedback

- 🐛 [Submit Issue](https://github.com/gitstq/WallPilot/issues)
- 💡 [Feature Request](https://github.com/gitstq/WallPilot/issues)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Made with ❤️ by WallPilot Contributors
</p>
