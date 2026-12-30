from enum import StrEnum

from PySide6 import QtCore


def get_settings() -> QtCore.QSettings:
    return QtCore.QSettings()


class Settings(StrEnum):
    SHOW_NAMES = "showNames"
    SHOW_PROPERTIES = "showProperties"
    COMPRESS_BRANCHES = "compressBranches"
    HIGH_REFRESH_RATE_MODE = "highRefreshRateMode"
    DISABLE_HARDWARE_ACCELERATION = "disableHardwareAcceleration"
    GEOMETRY = "geometry"
    FILES_VISIBLE = "filesVisible"
    SIDEBAR_VISIBLE = "sideBarVisible"
    SAVED_CONFIGS = "savedConfigData"
    PRESET_SHAS = "presetShas"
