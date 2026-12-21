# <img src="https://raw.githubusercontent.com/AbdyyEee/MSBF-Editor/main/msbf_editor/ui/files/icons/logo.svg" alt="Logo" width="40" align="top" /> MSBF Editor

[![Python Versions](https://img.shields.io/pypi/pyversions/msbf-editor.svg)](https://pypi.org/project/msbf-editor/)
[![License](https://img.shields.io/badge/license-GPL--2.0--or--later-blue.svg)](LICENSE)
[![PyPI version](https://badge.fury.io/py/msbf-editor.svg?)](https://badge.fury.io/py/msbf-editor)

MSBF Editor (based on [BOTW Event Editor](https://github.com/zeldamods/event-editor)) is a visual editor built with
PySide6 for revision 3 (`FLW3`) of the Nintendo MSBF file format.

![Screenshot One](https://raw.githubusercontent.com/AbdyyEee/MSBF-Editor/main/screenshots/s1.png)

The format includes but is not limited to the following games:

#### Switch/3DS

- **Tomodachi Life 3DS**
- **Animal Crossing: New Leaf**
- **Nintendo Badge Arcade**
- **Rusty's Real Deal Baseball**
- **The Legend of Zelda: A Link Between Worlds**
- **The Legend of Zelda: Triforce Heroes**
- **Pikmin 3 Deluxe**
- **Style Savvy: Trendsetters**

#### Wii/Wii U

- **Pikmin 3 (Wii U)**
- **Animal Crossing: Amiibo Festival**
- **The Legend of Zelda: Skyward Sword**

## What is supported?

- 1:1 reading, writing and creating of new MSBF files (`FLW3`).
- Full editing of Message, Branch, Event, Entry and Jump nodes (add, modify, link, unlink, deletion, etc).
- Built-in game presets, custom extensible node configuration system per game.
- Inline MSBT/UMSBT message previews (auto-detection or an override).

## What is planned?

* Second renderer option to prevent lag on larger flowcharts.
* Extra search functionality (by MSBT label, text, condition/event ID, node name)
* Copy paste, Undo/redo support.

## Installation Instructions

MSBF Editor has primarily been tested on Windows, but should work on macOS and Linux.

Install the latest version of [Python](https://www.python.org/downloads/) 3.14 (3.11-3.13 supported too).

Ensure **Add python.exe to PATH** is ticked:

![Add to Path Screenshot](https://raw.githubusercontent.com/AbdyyEee/MSBF-Editor/main/screenshots/add_to_path.png)

Then:

```bash 
# Windows
python -m pip install msbf-editor

# macOS / Linux (replace 3.14 with the version on your PC)
python3.14 -m pip install msbf-editor
```

Afterward, run the following command to start the app:

```bash 
msbf-editor
```

## Documentation

- [Overview & Usage Guide](https://github.com/AbdyyEee/MSBF-Editor/blob/main/docs/overview.md)
- [Loading, Creating & Editing Game Configurations](https://github.com/AbdyyEee/MSBF-Editor/blob/main/docs/config.md)
- [Previewing MSBT text & External MSBF jumps](https://github.com/AbdyyEee/MSBF-Editor/blob/main/docs/preview.md)

## Dependencies

- [PyLibMS](https://github.com/AbdyyEee/PyLibMS)
- [PySide6](https://pypi.org/project/PySide6/)
- [PySide6-Qlementine](https://pypi.org/project/PySide6-Qlementine/)

## Build Instructions

Clone the repository, then run `pip install`.

```bash
git clone https://github.com/AbdyyEee/MSBF-Editor.git
cd MSBF-Editor
pip install -e .
```

## AI Disclaimer

This entire project was designed and written by hand.

AI was only utilized for bug fixing, PySide6 API references/prototypes, and explanations on the original codebase.

## Credits

- [BOTW Event Editor](https://github.com/zeldamods/event-editor): Heavily inspired. Renderer is reused, among lots of
  other functionality.
- [Nintendo-File-Formats](https://nintendo-formats.com/libs/lms/msbf.html): Information for MSBF was obtained from the
  dedicated page for the format, one that I contributed heavily to.
