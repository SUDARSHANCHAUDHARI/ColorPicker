#!/usr/bin/env python3
# <xbar.title>ColorPicker</xbar.title>
# <xbar.version>1.0</xbar.version>
# <xbar.author>Sudarshan</xbar.author>
# <xbar.desc>Pick a colour (screen eyedropper) → copy as Compose / SwiftUI / hex / XML.</xbar.desc>
# <xbar.dependencies>python3</xbar.dependencies>
"""ColorPicker — SwiftBar/xbar plugin. Each item opens the colour panel and copies that format."""
import os
import sys

HELPER = os.path.join(os.path.dirname(os.path.realpath(__file__)), "colorpicker.py")
PY = sys.executable or "/usr/bin/python3"


def item(label, kind):
    # Quote paths so a space in the install path does not split the parameter.
    print(f'{label} | shell="{PY}" param1="{HELPER}" param2={kind} terminal=false')


print("🎨")
print("---")
item("Pick → Compose", "compose")
item("Pick → SwiftUI", "swiftui")
item("Pick → Hex", "hex")
item("Pick → Android XML", "xml")
print("---")
print("About ColorPicker")
print("-- Version: 1.0")
print("-- Author: Sudarshan Chaudhari")
print("-- Company: SudarshanTechLabs")
print("-- © 2026 SudarshanTechLabs. All rights reserved.")
print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
print("Refresh | refresh=true")
