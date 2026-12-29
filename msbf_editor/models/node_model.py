from collections.abc import Iterator
from enum import IntEnum, auto
from typing import Any

from lms.common.field.lms_field import LMS_FieldMap
from lms.flowchart.definitions.node import (
    LMS_BaseNode,
    LMS_BranchNode,
    LMS_EntryNode,
    LMS_EventNode,
    LMS_JumpNode,
    LMS_MessageNode,
)
from lms.flowchart.definitions.node_type import LMS_NodeType
from lms.flowchart.msbf import MSBF
from PySide6 import QtCore, QtGui

from msbf_editor.flowchart_data import NODE_COLORS, format_node_name


class NodeModelColumn(IntEnum):
    NAME = 0
    CONDITION_BRANCH_ID = auto()
    NEXT = auto()
    PROPERTIES = auto()


def make_node_icon(color: str) -> QtGui.QIcon:
    pixmap = QtGui.QPixmap(8, 8)
    pixmap.fill(QtCore.Qt.GlobalColor.transparent)

    with QtGui.QPainter(pixmap) as painter:
        painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
        painter.setBrush(QtGui.QColor(color))
        painter.setPen(QtCore.Qt.PenStyle.NoPen)
        painter.drawRoundedRect(0, 0, 8, 8, 2, 2)

    return QtGui.QIcon(pixmap)


class NodeModel(QtCore.QAbstractTableModel):
    def __init__(self, *kwargs) -> None:
        super().__init__(*kwargs)
        self.msbf: MSBF = None
        self.nodes: list[LMS_BaseNode] = None

        self.icons: dict[LMS_NodeType, QtGui.QIcon] = {
            LMS_NodeType.MESSAGE: make_node_icon(NODE_COLORS[LMS_NodeType.MESSAGE]),
            LMS_NodeType.BRANCH: make_node_icon(NODE_COLORS[LMS_NodeType.BRANCH]),
            LMS_NodeType.EVENT: make_node_icon(NODE_COLORS[LMS_NodeType.EVENT]),
            LMS_NodeType.ENTRY: make_node_icon(NODE_COLORS[LMS_NodeType.ENTRY]),
            LMS_NodeType.JUMP: make_node_icon(NODE_COLORS[LMS_NodeType.JUMP]),
        }

    def rowCount(self, parent) -> int:
        return 0 if self.nodes is None else len(self.nodes)

    def columnCount(self, parent) -> int:
        return 0 if self.nodes is None else len(NodeModelColumn)

    def setNodes(self, msbf: MSBF, nodes: Iterator[LMS_BaseNode] | None = None) -> None:
        self.beginResetModel()
        self.nodes = sorted(msbf if nodes is None else nodes, key=lambda n: n.id)
        self.msbf = msbf
        self.endResetModel()

    def headerData(self, section: int, orientation, role) -> str | None:
        if role != QtCore.Qt.DisplayRole:
            return None

        if orientation is not QtCore.Qt.Orientation.Horizontal:
            return None

        match section:
            case NodeModelColumn.NAME:
                return "Name"
            case NodeModelColumn.CONDITION_BRANCH_ID:
                return "Condition/Event ID"
            case NodeModelColumn.NEXT:
                return "Next"
            case NodeModelColumn.PROPERTIES:
                return "Properties"

        return None

    def data(self, index: QtCore.QModelIndex, role: QtCore.Qt.ItemDataRole) -> Any:
        if not index.isValid():
            return None

        node = self.nodes[index.row()]

        match role:
            case QtCore.Qt.ItemDataRole.DisplayRole:
                match index.column():
                    case NodeModelColumn.NAME:
                        return get_node_name(node, self.msbf)
                    case NodeModelColumn.CONDITION_BRANCH_ID:
                        if not isinstance(node, (LMS_BranchNode, LMS_EventNode)):
                            return "-"
                        return getattr(
                            node,
                            "condition_id"
                            if isinstance(node, LMS_BranchNode)
                            else "event_id",
                        )
                    case NodeModelColumn.NEXT:
                        if isinstance(node, LMS_BranchNode):
                            return "-"
                        elif node.next_node is None:
                            return "END"
                        elif isinstance(node, LMS_JumpNode) and node.msbf is not None:
                            return f"{node.type.name} #{node.id} ({node.msbf.flowchart_names[node.next_node]})"
                        else:
                            return get_node_name(node.next_node, self.msbf)
                    case NodeModelColumn.PROPERTIES:
                        return (
                            "-"
                            if isinstance(node, LMS_EntryNode)
                            else _format_encoded_paramters(node)
                        )
                    case _:
                        return "-"

            case QtCore.Qt.ItemDataRole.UserRole:
                return node
            case QtCore.Qt.ItemDataRole.DecorationRole:
                if index.column() == NodeModelColumn.NAME:
                    return self.icons[node.type]
                elif index.column() == NodeModelColumn.NEXT:
                    if node.next_node is not None:
                        return self.icons[node.next_node.type]
            case _:
                return None

        return None


def get_node_name(node: LMS_BaseNode, msbf: MSBF) -> str:
    name = format_node_name(node)

    match node:
        case LMS_EntryNode():
            return f"{name} ({msbf.flowchart_names[node]})"
        case LMS_JumpNode():
            if node.next_node in msbf.flowchart_names:
                return f"{name} ({msbf.flowchart_names[node.next_node]}) "
            elif node.msbf is not None:
                return f"EXTERNAL {name} ({node.msbf.flowchart_names[node.next_node]}) -> {node.msbf_name}"
            else:
                return name
        case _:
            return name


def _format_encoded_paramters(node: LMS_BaseNode) -> str:
    match node:
        case LMS_MessageNode():
            if node.msbt is not None and 0 <= node.label_index < len(node.msbt):
                return repr({"msbt": node.msbt_name, "label": node.msbt_entry.name})
            else:
                return repr(
                    {"msbt_index": node.msbt_index, "label_index": node.label_index}
                )
        case LMS_BranchNode() | LMS_EventNode():
            return (
                repr(node.parameter_value)
                if not isinstance(node.parameter_value, LMS_FieldMap)
                else repr(node.parameter_value.to_dict())
            )
        case LMS_JumpNode():
            return repr({"msbf_index": node.msbf_index}) if node.msbf is None else "-"
