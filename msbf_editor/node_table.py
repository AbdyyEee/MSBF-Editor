from collections.abc import Iterator
from typing import Any

from lms.flowchart.definitions.node import LMS_BaseNode, LMS_BranchNode, LMS_EventNode
from lms.flowchart.definitions.node_type import LMS_NodeType
from lms.titleconfig.definitions.nodes import NodeDefinition
from PySide6 import QtCore, QtGui, QtWidgets

from msbf_editor.flowchart_data import FlowchartData
from msbf_editor.models.node_model import NodeModel


class SortableNodeTypeProxy(QtCore.QSortFilterProxyModel):
    def __init__(self, parent: Any) -> None:
        super().__init__(parent)
        self.node_type: LMS_NodeType | None = None
        self.definition: NodeDefinition | None = None

    def filterAcceptsRow(
        self, source_row: int, source_parent: QtCore.QModelIndex
    ) -> bool:
        index = self.sourceModel().index(source_row, 0, source_parent)
        node: LMS_BaseNode = index.data(QtCore.Qt.ItemDataRole.UserRole)

        if self.node_type is not None and node.type != self.node_type:
            return False

        if isinstance(node, (LMS_BranchNode, LMS_EventNode)):
            if self.definition is not None and node.definition != self.definition:
                return False

        return True


class NodeTable(QtWidgets.QTableView):
    jumpToNodeRequested = QtCore.Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.flow_data: FlowchartData = None

        self.node_model = NodeModel()
        self.proxy = SortableNodeTypeProxy(self)
        self.proxy.setSourceModel(self.node_model)
        self.setModel(self.proxy)

        self.setSelectionBehavior(
            QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.horizontalHeader().setSectionResizeMode(
            QtWidgets.QHeaderView.ResizeMode.Stretch
        )

        self.setContextMenuPolicy(QtCore.Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._showCustomContextMenu)

    def sortBasedOnType(self, node_type: LMS_NodeType | None) -> None:
        self.proxy.node_type = node_type
        self.proxy.invalidateFilter()

    def sortBasedOnDefinition(self, definition: NodeDefinition | None) -> None:
        self.proxy.definition = definition
        self.proxy.invalidateFilter()

    def setNodes(
        self, flow_data: FlowchartData, nodes: Iterator[LMS_BaseNode] | None = None
    ) -> None:
        self.flow_data = flow_data
        self.node_model.setNodes(flow_data.msbf, nodes)

    def onJumpRequested(self, node_id: int) -> None:
        node = self.flow.msbf[node_id]
        self.jumpToNodeRequested.emit(node.id)

    def _showCustomContextMenu(self, pos: QtCore.QPoint) -> None:
        node_index = self.indexAt(pos)

        # Case not selected actions here
        if not node_index.isValid():
            return

        menu = QtWidgets.QMenu()
        node = node_index.data(QtCore.Qt.ItemDataRole.UserRole)

        jump_to_action = QtGui.QAction("Jump to node", self)
        jump_to_action.triggered.connect(lambda: self.jumpToNodeRequested.emit(node.id))

        menu.addAction(jump_to_action)
        menu.exec(self.viewport().mapToGlobal(pos))
