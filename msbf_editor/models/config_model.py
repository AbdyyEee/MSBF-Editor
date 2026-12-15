from enum import IntEnum
from typing import Any, get_args

from lms.titleconfig.config import TitleConfig
from PySide6 import QtCore, QtGui

from msbf_editor.paths import get_app_data_directory
from msbf_editor.settings import Settings, get_settings


class ConfigMode(IntEnum):
    PRESET = 0
    LOCAL = 1


UPDATE_BRUSH = QtGui.QBrush(QtGui.QColor("#eba23b"))

# Hidden configs (games without MSBF)
HIDDEN_CONFIGS = ("Tomodachi Life Living the Dream",)


class ConfigModel(QtCore.QAbstractListModel):
    def __init__(self, *kwargs) -> None:
        super().__init__(*kwargs)
        self.settings = get_settings()
        self.mode: ConfigMode = ConfigMode.PRESET

        self.custom_directory = get_app_data_directory("local")
        self.remote_shas: dict[str, str] = {}

        self.local_files: tuple[str, ...] = None

        # Fallback for default PyLibMS game presets in case user is offline
        self.preset_files = tuple(
            name
            for name in get_args(TitleConfig.GAME_PRESET)
            if name not in HIDDEN_CONFIGS
        )

    @property
    def configs(self) -> tuple[str, ...]:
        return self.local_files if self.mode == ConfigMode.LOCAL else self.preset_files

    def setPresets(self, preset_sha_map: dict[str, str]) -> None:
        self.beginResetModel()
        self.remote_shas = preset_sha_map
        self.preset_files = tuple(
            name for name in preset_sha_map if name not in HIDDEN_CONFIGS
        )
        self.endResetModel()

    def configHasUpdate(self, config: str) -> bool:
        if not (self.custom_directory / f"{config}.yaml").exists():
            return False

        remote_sha = self.remote_shas.get(config)
        saved_sha = self.settings.value(f"{Settings.PRESET_SHAS}/{config}")

        if remote_sha is None or saved_sha is None:
            return False

        return remote_sha != saved_sha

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
                return (
                    f"{config} (Update available)"
                    if self.configHasUpdate(config)
                    else config
                )
            case QtCore.Qt.ItemDataRole.UserRole:
                return config
            case QtCore.Qt.ItemDataRole.DecorationRole:
                return QtGui.QIcon(":icons/icons/tune.svg")
            case QtCore.Qt.ItemDataRole.ForegroundRole:
                if self.configHasUpdate(config):
                    return UPDATE_BRUSH

        return None
