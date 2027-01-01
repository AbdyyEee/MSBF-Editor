# <img src="https://raw.githubusercontent.com/AbdyyEee/MSBF-Editor/main/msbf_editor/ui/files/icons/logo.svg" alt="Logo" width="40" align="top" /> MSBF Editor

[![Python Versions](https://img.shields.io/pypi/pyversions/msbf-editor.svg)](https://pypi.org/project/msbf-editor/)
[![License](https://img.shields.io/badge/license-GPL--2.0--or--later-blue.svg)](LICENSE)
[![PyPI version](https://badge.fury.io/py/msbf-editor.svg?)](https://badge.fury.io/py/msbf-editor)

MSBF Editor (based on [BOTW Event Editor](https://github.com/zeldamods/event-editor)) is a visual editor for revision 3
(`FLW3`) of the Nintendo MSBF file format.

![Screenshot One](https://raw.githubusercontent.com/AbdyyEee/MSBF-Editor/main/screenshots/s1.png)

**The format includes but is not limited to the following games:**

| Game                                           | Platform |
|------------------------------------------------|----------|
| **Tomodachi Life**                             | 3DS      |
| **Animal Crossing: New Leaf**                  | 3DS      |
| **Animal Crossing: Happy Home Designer**       | 3DS      |
| **Nintendo Badge Arcade**                      | 3DS      |
| **Rusty's Real Deal Baseball**                 | 3DS      |
| **The Legend of Zelda: A Link Between Worlds** | 3DS      |
| **The Legend of Zelda: Tri Force Heroes**      | 3DS      |
| **Style Savvy: Trendsetters**                  | 3DS      |
| **Pikmin 3 Deluxe**                            | Switch   |
| **Pikmin 3**                                   | Wii U    |
| **Animal Crossing: amiibo Festival**           | Wii U    |
| **The Legend of Zelda: Skyward Sword**         | Wii      |

> [!NOTE]
> The above table describes games that utilize the format, not necessarily which games have built-in configs.

## Installation Instructions

MSBF Editor has primarily been tested on Windows, but should work on macOS and Linux.

Install [Python](https://www.python.org/downloads/) (3.11-3.14 supported).

Ensure **Add python.exe to PATH** is ticked (screenshot will look different based on the OS):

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

The editor has a built-in system on boot to prompt if an update is available. If you are having troubles updating run the following command:

```bash
python -m pip install --upgrade msbf-editor PyLibMS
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

This entire project was designed and written by hand. The MSBF format was documented by me over the years.

AI was only utilized for bug fixing, code references/prototypes, and explanations on the original codebase.

## Contributing

Contributions are welcome. Any AI use should also be described. For any bugs or suggestions, make an issue or a pull
request.

For contributing to presets, make a pull request with changes to the `yaml` file in
the [PyLibMS](https://github.com/AbdyyEee/PyLibMS/tree/main/lms/presets) repository. MSBF Editor will automatically show
any added/updated data.

## Credits

- [BOTW Event Editor](https://github.com/zeldamods/event-editor): Heavily inspired. Renderer is reused, among lots of
  other functionality.
- [Nintendo-File-Formats](https://nintendo-formats.com/libs/lms/msbf.html): Information for MSBF was obtained from the
  dedicated page for the format, one that I contributed heavily to.
- [SS-Decomp](https://github.com/zeldaret/ss): Referenced when documenting MSBF.
