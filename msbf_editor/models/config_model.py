from enum import IntEnum
from pathlib import Path
from typing import Any, get_args

from msbf_editor.paths import get_app_data_directory
from PySide6 import QtCore, QtGui

from lms.titleconfig.config import TitleConfig


class ConfigMode(IntEnum):
    PRESET = 0
    LOCAL = 1


# Hidden configs (games without MSBF)
HIDDEN_CONFIGS = ("Tomodachi Life Living the Dream",)


class ConfigModel(QtCore.QAbstractListModel):
    def __init__(self, *kwargs) -> None:
        super().__init__(*kwargs)
        self.mode: ConfigMode = ConfigMode.PRESET

        self.custom_directory = get_app_data_directory("local")
        # Fallback for default PyLibMS game presets in case user is offline

        self.local_files: tuple[str, ...] = None
        self.preset_files = tuple(
            name
            for name in get_args(TitleConfig.GAME_PRESET)
            if name not in HIDDEN_CONFIGS
        )

    @property
    def configs(self) -> tuple[str, ...]:
        return self.local_files if self.mode == ConfigMode.LOCAL else self.preset_files

    def setPresets(self, presets: tuple[str, ...]) -> None:
        self.beginResetModel()
        self.preset_files = tuple(
            name for name in presets if name not in HIDDEN_CONFIGS
        )
        self.endResetModel()

    def setMode(self, mode: ConfigMode) -> None:
        self.beginResetModel()
        self.mode = mode
        self.local_files = tuple(
            [path.stem for path in self.custom_directory.glob("*.yaml")]
        )
        self.endResetModel()

    def rowCount(self, parent) -> int:
        return len(self.configs)

    def data(self, index: QtCore.QModelIndex, role: int) -> Any:
        if not index.isValid():
            return None

        config = self.configs[index.row()]

        match role:
            case QtCore.Qt.ItemDataRole.DisplayRole:
                return config.stem if isinstance(config, Path) else config
            case QtCore.Qt.ItemDataRole.UserRole:
                return config
            case QtCore.Qt.ItemDataRole.DecorationRole:
                return QtGui.QIcon(":icons/icons/tune.svg")

        return None
