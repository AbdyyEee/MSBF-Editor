from enum import IntEnum

from lms.flowchart.definitions.node import (
    LMS_BaseNode,
    LMS_BranchNode,
    LMS_EventNode,
    LMS_JumpNode,
    LMS_MessageNode,
)
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6Qlementine import TextRole

from msbf_editor.flowchart_data import NODE_COLORS, FlowchartData, format_node_name
from msbf_editor.ui.node_editor_ui import Ui_NodeEditor


class StackPage(IntEnum):
    MESSAGE = 0
    BRANCH = 1
    EVENT = 2
    JUMP = 3
    DEFAULT = 4


class NodeEditor(QtWidgets.QWidget):
    nodeDataChanged = QtCore.Signal(int)
    jumpToNodeRequested = QtCore.Signal(int)
    loadJumpTargetRequested = QtCore.Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.flow_data = None
        self.ui = Ui_NodeEditor()
        self.ui.setupUi(self)
        self.node: LMS_BaseNode = None

        self.ui.labelContainer.setVisible(False)
        self.ui.applyContainer.setVisible(False)

        self.ui.nodeLabel.setRole(TextRole.H5)
        self.ui.nodeStack.setCurrentIndex(StackPage.DEFAULT)
        self.ui.applyButton.clicked.connect(self.onApplyButtonClicked)
        self.ui.cancelButton.clicked.connect(self.onCancelButtonClicked)

        self.ui.nodeStack.jumpToCaseRequested.connect(self.jumpToNodeRequested)
        self.ui.nodeStack.nodeDataChanged.connect(self.onNodeDataChanged)

    def keyPressEvent(self, event: QtGui.QKeyEvent, /) -> None:
        pending_changes = self.ui.applyContainer.isVisible()
        if event.key() in (QtCore.Qt.Key.Key_Return, QtCore.Qt.Key.Key_Enter) and pending_changes:
            self.onApplyButtonClicked()
            return
        elif event.key() == QtCore.Qt.Key.Key_Escape and pending_changes:
            self.onCancelButtonClicked()
            return

        super().keyPressEvent(event)

    def setDefaultPage(self) -> None:
        self.ui.labelContainer.setVisible(False)
        self.ui.nodeStack.setCurrentIndex(StackPage.DEFAULT)
        self.ui.applyContainer.setVisible(False)

    def setData(self, node: LMS_BaseNode, flow_data: FlowchartData) -> None:
        self.node = node
        self.flow_data = flow_data

        self.ui.labelContainer.setVisible(True)
        self.ui.applyContainer.setVisible(False)
        self.ui.nodeLabel.setText(format_node_name(node))
        self.ui.nodeFrame.setStyleSheet(f"QFrame {{ background-color: {NODE_COLORS[node.type]}; border-radius: 2px; }}")
        self.ui.nodeStack.setData(node, flow_data)

        match node:
            case LMS_MessageNode():
                self.ui.nodeStack.setCurrentIndex(StackPage.MESSAGE)
            case LMS_BranchNode():
                self.ui.nodeStack.setCurrentIndex(StackPage.BRANCH)
            case LMS_EventNode():
                self.ui.nodeStack.setCurrentIndex(StackPage.EVENT)
            case LMS_JumpNode():
                self.ui.nodeStack.setCurrentIndex(StackPage.JUMP)

    def onNodeDataChanged(self) -> None:
        self.ui.applyContainer.setVisible(True)
        self.ui.nodeLabel.setText(f"*{format_node_name(self.node)}")

    def onApplyButtonClicked(self) -> None:
        self.ui.nodeStack.applyChanges()
        self.ui.applyContainer.setVisible(False)
        self.ui.nodeLabel.setText(format_node_name(self.node))
        self.nodeDataChanged.emit(self.node.id)

    def onCancelButtonClicked(self) -> None:
        self.ui.applyContainer.setVisible(False)
        self.ui.nodeLabel.setText(format_node_name(self.node))
        self.setData(self.node, self.flow_data)
