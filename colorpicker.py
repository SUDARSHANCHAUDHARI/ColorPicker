#!/usr/bin/env python3
"""
colorpicker.py — ColorPicker helper (SudarshanTechLabs)

Opens the macOS color panel (its magnifier can sample any pixel on screen), then copies
the picked colour as code in the requested format and shows it. Stdlib only.

Formats: compose | swiftui | hex | xml

Usage:
  python3 colorpicker.py compose        # pick → copy Compose Color(0xFF……)
  python3 colorpicker.py swiftui|hex|xml
  python3 colorpicker.py --test 255 0 0 compose   # convert without the picker (for testing)
  python3 colorpicker.py --about
"""
import sys
import subprocess

ABOUT = ("\n  ColorPicker v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def notify(msg: str):
    # Pass the text as an argument, never spliced into the AppleScript source.
    subprocess.run(["osascript", "-e", "on run argv",
                    "-e", 'display notification (item 1 of argv) with title "ColorPicker"',
                    "-e", "end run", msg], check=False)


def pbcopy(text: str):
    subprocess.run(["pbcopy"], input=text, text=True, check=False)


def pick_rgb():
    """Return (r,g,b) 0-255 from the macOS color panel, or None if cancelled."""
    r = subprocess.run(["osascript", "-e", "choose color default color {32768, 32768, 32768}"],
                       capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        return None
    try:
        parts = [int(x) for x in r.stdout.strip().split(",")]
        if len(parts) < 3:
            return None
        return tuple(round(v * 255 / 65535) for v in parts[:3])
    except ValueError:
        return None


def fmt(rgb, kind: str) -> str:
    r, g, b = rgb
    hexs = f"{r:02X}{g:02X}{b:02X}"
    if kind == "hex":
        return f"#{hexs}"
    if kind == "xml":
        return f"#{hexs}"
    if kind == "compose":
        return f"Color(0xFF{hexs})"
    if kind == "swiftui":
        return (f"Color(red: {r/255:.3f}, green: {g/255:.3f}, blue: {b/255:.3f})")
    return f"#{hexs}"


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--about":
        print(ABOUT)
        return
    if len(sys.argv) >= 6 and sys.argv[1] == "--test":
        rgb = (int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
        if not all(0 <= v <= 255 for v in rgb):
            sys.exit("r, g, b must be 0-255")
        print(fmt(rgb, sys.argv[5]))
        return
    kind = sys.argv[1] if len(sys.argv) > 1 else "compose"
    rgb = pick_rgb()
    if rgb is None:
        return
    code = fmt(rgb, kind)
    pbcopy(code)
    notify(f"Copied: {code}")


if __name__ == "__main__":
    main()
