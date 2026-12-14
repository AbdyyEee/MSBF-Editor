from PySide6 import QtCore, QtGui

from lms.source_extension import FileExtension


class EditorIconProvider(QtGui.QAbstractFileIconProvider):
    def __init__(self, parent=None):
        super().__init__(parent)
        # TODO: make a custom icon
        self._icon = QtGui.QIcon(r":/icons/icons/file.svg")

    def icon(self, info: QtCore.QFileInfo) -> QtGui.QIcon:
        if isinstance(info, QtCore.QFileInfo):
            if info.isDir():
                return super().icon(info)

            if f".{info.suffix()}" == FileExtension.MSBF:
                return self._icon

            return super().icon(info)
        else:
            return super().icon(info)
