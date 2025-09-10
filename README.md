
# Restify98 

*A retro Windows 98–style break reminder app for healthy screen habits*

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/Tkinter-GUI-lightgrey.svg)](https://docs.python.org/3/library/tkinter.html)
[![macOS](https://img.shields.io/badge/macOS-.app%20bundle-black.svg)](#-快速开始)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](#-许可证)

Classic **Windows 98–inspired** design with forced fullscreen breaks.
Helps you practice the **20-20-20 rule**: every 20 minutes, rest your eyes for 20 seconds.

---

## ✨ Features

* 🕐 **20-minute timer** — auto-trigger break every 20 min
* 🖥️ **Fullscreen black screen** — cannot be covered by other windows
* ⏰ **60s countdown** — large pixel numbers during break
* 🎮 **Retro pixel style** — Press Start 2P font, Windows 98 palette
* 🛑 **STOP button** — end break early anytime
* 📱 **macOS native app** — prebuilt `.app` available

---

## 🎨 UI Preview

### Main Window

* Windows 98–style blue background
* Time left: `ETA: 20分00秒`
* Status bar: `☆★ただいま絶好調に作動中★☆`

### Break Screen

* Full black background
* Large countdown digits in center
* Green **STOP** button at bottom

---

## 🚀 Quick Start

### Method 1: Prebuilt (Recommended)

1. Download `dist/Restify98.app`
2. Double-click to run

### Method 2: Run from Source

```bash
git clone <repository-url>
cd Restify98
pip install -r requirements.txt
python main.py
```

---

## 📦 Project Structure

```text
Restify98/
├── main.py              # Main entry
├── screen_timer.py      # Timer logic
├── win98_style.py       # Windows 98 style definitions
├── setup.py             # Packaging config
├── clean.py             # Clean build script
├── create_icon.py       # Icon generation
├── requirements.txt     # Dependencies
├── build_mac.spec       # macOS build config
├── introduction.md      # Product spec
├── pixel-font.ttf       # Pixel font
└── dist/
    └── Restify98.app    # Packaged macOS app
```

---

## 🛠 Development

### Requirements

* Python **3.7+**
* Tkinter (bundled with Python)
* Pillow (image processing)
* py2app (macOS packaging)

### Packaging

```bash
python clean.py
python setup.py py2app
# or
pyinstaller build_mac.spec
```

### Customization

* Change `interval` in `screen_timer.py` to adjust timer
* Change fonts/colors in `main.py` to tweak style

---

## 📝 Usage

1. Launch app → small central window appears
2. Normal use → countdown visible, keep working
3. After 20 min → fullscreen black with 60s countdown
4. End break:

   * Wait 60s, or
   * Click **STOP** button
5. Timer restarts automatically

---

## 🎯 Design Philosophy

* **20-20-20 rule**: look 20 feet away for 20s every 20 min
* **Windows 98 nostalgia**: retro OS vibes
* **Pixel art aesthetics**: old-school game feel
* **Forced breaks**: fullscreen ensures you cannot ignore it

---

## 🔧 Troubleshooting

### Common Issues

1. Font missing → ensure `pixel-font.ttf` exists
2. Fullscreen not working → macOS may require Accessibility permission
3. App won’t start → check Python version & dependencies

### Logs

Located at: `~/.cursor-tutor/20min/restify98.log`

---

## 📄 License

MIT License — see [LICENSE](LICENSE)

---
