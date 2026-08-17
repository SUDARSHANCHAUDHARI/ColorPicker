<h1 align="center">ColorPicker</h1>

<p align="center">Opens the macOS color panel (its magnifier can sample any pixel on screen), then copies the picked colour as…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Opens the macOS color panel (its magnifier can sample any pixel on screen), then copies the picked colour as code in the requested format and shows it. Stdlib only. Formats: compose | swiftui | hex | xml

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="ColorPicker screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Requires [SwiftBar](https://github.com/swiftbar/SwiftBar) (or xbar). Clone the repo, symlink the plugin into your SwiftBar plugins folder, then refresh SwiftBar.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/ColorPicker.git
# use your SwiftBar plugins folder (set in SwiftBar → Preferences)
ln -sf "$PWD/ColorPicker/colorpickerbar.py" "$HOME/Library/Application Support/SwiftBar/Plugins/colorpickerbar.py"
```

## Usage

```bash
python3 colorpicker.py compose        # pick → copy Compose Color(0xFF……)
python3 colorpicker.py swiftui|hex|xml
python3 colorpicker.py --test 255 0 0 compose   # convert without the picker (for testing)
python3 colorpicker.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**ColorPicker** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
