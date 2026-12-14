from msbf_editor.flowchart_data import FlowchartData, FlowDataChangeReason
from msbf_editor.models.branch_node_model import BranchNodeModel
from PySide6 import QtCore, QtGui, QtWidgets

from lms.flowchart.definitions.node import LMS_BranchNode


class CaseTable(QtWidgets.QTableView):
    jumpToCaseRequested = QtCore.Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.flow_data: FlowchartData = None
        self.node: LMS_BranchNode = None

        self.branch_model = BranchNodeModel()
        self.setModel(self.branch_model)

        self.horizontalHeader().setSectionResizeMode(
            QtWidgets.QHeaderView.ResizeMode.Stretch
        )
        self.customContextMenuRequested.connect(self._showCustomContextMenu)

    def setNode(self, node: LMS_BranchNode, flow_data: FlowchartData) -> None:
        self.node = node
        self.flow_data = flow_data
        self.branch_model.setNode(node)

    def _showCustomContextMenu(self, pos: QtCore.QPoint) -> None:
        case = self.indexAt(pos)
        menu = QtWidgets.QMenu()

        # Case not selected actions here
        if not case.isValid():
            return

        case_selected = case.data(QtCore.Qt.ItemDataRole.UserRole)

        # Moving cases up / down
        # Account for bounds for each
        if case.row():
            move_up_action = QtGui.QAction("Move case up", self)
            move_up_action.triggered.connect(lambda: self._moveCase(case.row(), True))
            menu.addAction(move_up_action)

        if case.row() != len(self.node.branches) - 1:
            move_down_action = QtGui.QAction("Move case down", self)
            move_down_action.triggered.connect(
                lambda: self._moveCase(case.row(), False)
            )
            menu.addAction(move_down_action)

        if case_selected is not None:
            jump_to_action = QtGui.QAction("Jump to case", self)
            jump_to_action.triggered.connect(
                lambda _: self.jumpToCaseRequested.emit(case_selected.id)
            )
            menu.addAction(jump_to_action)

        menu.exec(self.viewport().mapToGlobal(pos))

    def _moveCase(self, current_index: int, upwards: bool) -> None:
        next_index = current_index - 1 if upwards else current_index + 1

        to_swap = self.node.branches[next_index]
        self.node.set_branch_case(next_index, self.node.branches[current_index])
        self.node.set_branch_case(current_index, to_swap)
        self.selectionModel().clearSelection()
        self.selectionModel().setCurrentIndex(
            self.currentIndex().siblingAtRow(next_index),
            QtCore.QItemSelectionModel.Select,
        )
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)
        self.branch_model.setNode(self.node)
