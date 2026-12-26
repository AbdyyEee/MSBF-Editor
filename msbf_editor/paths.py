from pathlib import Path

from PySide6 import QtCore, QtGui


def open_path(path: Path | str) -> None:
    QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(str(path)))


def get_app_data_directory(subdirectory: str | None = None) -> Path:
    base = Path(
        QtCore.QStandardPaths.writableLocation(
            QtCore.QStandardPaths.StandardLocation.AppLocalDataLocation
        )
    )
    path = base / subdirectory if subdirectory else base
    path.mkdir(parents=True, exist_ok=True)
    return path
