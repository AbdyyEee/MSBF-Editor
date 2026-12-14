from enum import IntEnum
from typing import Any

from msbf_editor.flowchart_data import format_node_name
from PySide6 import QtCore

from lms.flowchart.definitions.node import LMS_BaseNode, LMS_BranchNode


class BranchNodeColumn(IntEnum):
    CASE = 0
    NAME = 1


class BranchNodeModel(QtCore.QAbstractTableModel):
    def __init__(self, *kwargs) -> None:
        super().__init__(*kwargs)
        self.node: LMS_BranchNode = None

    def rowCount(self, parent) -> int:
        return 0 if self.node is None else self.node.case_count

    def columnCount(self, parent) -> int:
        return 0 if self.node is None else len(BranchNodeColumn)

    def setNode(self, node: LMS_BranchNode) -> None:
        self.beginResetModel()
        self.node = node
        self.endResetModel()

    def append(self, node: LMS_BaseNode | None) -> None:
        row = self.node.case_count
        self.beginInsertRows(QtCore.QModelIndex(), row, row)
        self.node.add_branch(node)
        self.endInsertRows()
        return self.index(row, 0)

    def headerData(self, section: int, orientation, role) -> str | None:
        if role != QtCore.Qt.DisplayRole:
            return None

        if orientation is not QtCore.Qt.Orientation.Horizontal:
            return None

        match section:
            case BranchNodeColumn.CASE:
                return "Case"
            case BranchNodeColumn.NAME:
                return "Name"
            case _:
                return ""

    def data(self, index: QtCore.QModelIndex, role: QtCore.Qt.ItemDataRole) -> Any:
        if not index.isValid():
            return None

        match role:
            case QtCore.Qt.ItemDataRole.DisplayRole:
                node: LMS_BaseNode = self.node.branches[index.row()]
                match index.column():
                    case BranchNodeColumn.CASE:
                        return self.node.get_case_options()[index.row()].label
                    case BranchNodeColumn.NAME:
                        return "END" if node is None else format_node_name(node)
                    case _:
                        return ""
            case QtCore.Qt.ItemDataRole.UserRole:
                return self.node.branches[index.row()]
            case _:
                return None
