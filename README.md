# ColorPicker

Menu-bar colour picker (SwiftBar/xbar plugin + helper). Opens the macOS colour panel — use its
magnifier to sample any pixel on screen — then copies the colour as code. Stdlib only.

Formats: **Compose** `Color(0xFFRRGGBB)`, **SwiftUI** `Color(red:…,green:…,blue:…)`, **Hex** `#RRGGBB`, **Android XML** `#RRGGBB`.

## Install (SwiftBar)
```bash
ln -sf "$PWD/colorpickerbar.py" \
  "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/colorpickerbar.py"
```
Only `colorpickerbar.py` goes in the plugin dir; it calls `colorpicker.py`.

## Use
🎨 → Pick → Compose / SwiftUI / Hex / Android XML → colour panel opens → pick → copied to clipboard.

CLI: `python3 colorpicker.py compose|swiftui|hex|xml` · `--test R G B FMT` · `--about`
