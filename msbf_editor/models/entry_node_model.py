import re
from typing import Any

from lms.flowchart.definitions.node import LMS_EntryNode
from lms.flowchart.msbf import MSBF
from PySide6 import QtCore, QtGui, QtWidgets

FADED_BRUSH = QtGui.QBrush(QtGui.QColor("#4d4d4d"))


# Taken directly from BOTW event-editor
class EntryNodeModel(QtCore.QAbstractListModel):
    HiddenRole = QtCore.Qt.ItemDataRole.UserRole + 1
    visibilityChanged = QtCore.Signal()
    flowchartRenamed = QtCore.Signal()

    def __init__(self, *kwargs) -> None:
        super().__init__(*kwargs)
        self.msbf: MSBF | None = None
        self.entries: list[LMS_EntryNode] = []
        self.hidden_entries: set[LMS_EntryNode] = set()
        self.visible_icon = QtGui.QIcon(":/icons/icons/visibility.svg")
        self.hidden_icon = QtGui.QIcon(":/icons/icons/visibility_off.svg")

    def append(self, entry: LMS_EntryNode) -> QtCore.QModelIndex:
        self.beginInsertRows(QtCore.QModelIndex(), len(self.entries), len(self.entries))
        self.entries.append(entry)
        self.endInsertRows()
        return self.index(len(self.entries) - 1, 0)

    def removeRow(self, row: int) -> bool:
        self.beginRemoveRows(QtCore.QModelIndex(), row, row)
        entry = self.entries.pop(row)
        self.hidden_entries.discard(entry)
        self.endRemoveRows()
        return True

    def flags(self, index: QtCore.QModelIndex) -> QtCore.Qt.ItemFlags:
        return QtCore.Qt.ItemIsEditable | super().flags(index)

    def setNodes(self, msbf: MSBF, hidden_names: set[str] | None) -> None:
        self.beginResetModel()
        self.msbf = msbf

        self.entries = (
            list(self.msbf.flowcharts.values())
            if self.msbf and self.msbf.flowcharts
            else []
        )

        if self.msbf is not None and hidden_names is not None:
            self.hidden_entries = {
                entry
                for name, entry in self.msbf.flowcharts.items()
                if name in hidden_names
            }
        else:
            self.hidden_entries.clear()

        self.endResetModel()

    def rowCount(self, parent) -> int:
        return len(self.entries)

    def toggleRowVisibility(self, row: int) -> bool:
        if not (0 <= row < len(self.entries)):
            return False

        entry = self.entries[row]
        if entry in self.hidden_entries:
            self.hidden_entries.remove(entry)
        else:
            self.hidden_entries.add(entry)

        index = self.createIndex(row, 0)
        self.dataChanged.emit(index, index, [QtCore.Qt.DecorationRole, self.HiddenRole])
        self.visibilityChanged.emit()
        return True

    def setData(self, index: QtCore.QModelIndex, value, role) -> bool:
        if role == self.HiddenRole and index.isValid():
            return self.toggleRowVisibility(index.row())

        if role != QtCore.Qt.ItemDataRole.EditRole or not index.isValid():
            return False

        if (
            not isinstance(value, str)
            or not value
            or re.match(r"^Event(\d)+$", value) is not None
            or value == "*j32"
        ):
            QtWidgets.QMessageBox.critical(
                None, "Cannot rename", f'"{value}" is an invalid entry node name.'
            )
            return False

        flowchart_name = self.msbf.flowchart_names[self.entries[index.row()]]
        if flowchart_name == value:
            return False

        if value in self.msbf.flowcharts:
            QtWidgets.QMessageBox.critical(
                None,
                "Cannot rename",
                f'"{value}" is already used by another entry node.',
            )
            return False

        self.msbf.rename_flowchart(flowchart_name, value)
        self.flowchartRenamed.emit()
        self.dataChanged.emit(index, index)
        return True

    def data(self, index: QtCore.QModelIndex, role: int) -> Any:

        match role:
            case self.HiddenRole:
                return self.entries[index.row()] in self.hidden_entries
            case QtCore.Qt.ItemDataRole.ForegroundRole:
                if self.entries[index.row()] in self.hidden_entries:
                    return FADED_BRUSH
            case QtCore.Qt.ItemDataRole.DecorationRole:
                return (
                    self.hidden_icon
                    if self.entries[index.row()] in self.hidden_entries
                    else self.visible_icon
                )
            case QtCore.Qt.ItemDataRole.UserRole:
                return self.entries[index.row()]
            case (
                QtCore.Qt.ItemDataRole.DisplayRole
                | QtCore.Qt.ItemDataRole.EditRole
                | QtCore.Qt.ItemDataRole.ToolTipRole
            ):
                return self.msbf.flowchart_names[self.entries[index.row()]]

        return None
