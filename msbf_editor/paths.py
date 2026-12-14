from pathlib import Path

from PySide6 import QtCore


def get_app_data_directory(subdirectory: str | None = None) -> Path:
    base = Path(
        QtCore.QStandardPaths.writableLocation(
            QtCore.QStandardPaths.StandardLocation.AppLocalDataLocation
        )
    )
    path = base / subdirectory if subdirectory else base
    path.mkdir(parents=True, exist_ok=True)
    return path
