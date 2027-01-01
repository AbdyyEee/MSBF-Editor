from __future__ import annotations

import json
import os

from lms.common.field.lms_datatype import LMS_DataType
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
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtWebEngineWidgets import QWebEngineView

from msbf_editor.converter import msbf_to_dict
from msbf_editor.entry_list import EntryList
from msbf_editor.flowchart_data import FlowchartData, FlowDataChangeReason
from msbf_editor.node_widgets import NodeDialog, ReferenceDialog, get_node

DEFAULT_POPUP_WIDTH = 700
DEFAULT_POPUP_HEIGHT = 400

NODE_MIME = "msbf/node"


class FlowchartWebObject(QtCore.QObject):
    flowDataChanged = QtCore.Signal()
    fileLoaded = QtCore.Signal(MSBF)
    screenRefreshRateChanged = QtCore.Signal(float)

    nodeNameVisibilityChanged = QtCore.Signal(bool)
    nodePropertiesVisibilityChanged = QtCore.Signal(bool)

    actionProhibitionChanged = QtCore.Signal(bool)
    selectRequested = QtCore.Signal(int)

    def __init__(self, view: FlowchartView) -> None:
        super().__init__(view)
        self.view = view

    @QtCore.Slot(result=str)
    def getJson(self) -> str:
        if (data := self.getData()) is None:
            return ""

        return json.dumps(data, default=lambda x: str(x))

    def getData(self) -> list | None:
        if self.view.flow_data is None or self.view.flow_data.msbf is None:
            return None

        hidden_entries = self.view.entry_list.entry_node_model.hidden_entries
        return msbf_to_dict(self.view.flow_data, hidden_entries, self.view.compress_branch_cases)

    @QtCore.Slot()
    def emitReadySignal(self):
        self.view.readySignal.emit()

    @QtCore.Slot(int)
    def emitEventSelectedSignal(self, node_id: int) -> None:
        self.view.nodeSelected.emit(int(node_id))

    @QtCore.Slot()
    def emitReloadedSignal(self) -> None:
        self.view.reloadedSignal.emit()

    @QtCore.Slot()
    def addNode(self) -> None:
        self.view.webAddNode()

    @QtCore.Slot(int)
    def addCaseToBranch(self, node_id: int) -> None:
        self.view.webAddCaseToBranch(int(node_id))

    @QtCore.Slot(int)
    def addEndToBranch(self, node_id: int) -> None:
        self.view.webAddEndToBranch(int(node_id))

    @QtCore.Slot(int)
    def setCaseCount(self, node_id: int) -> None:
        self.view.webSetCaseCount(int(node_id))

    @QtCore.Slot(int)
    def removeEntry(self, node_id: int) -> None:
        self.view.webRemoveEntry(node_id)

    @QtCore.Slot(int)
    def removeNode(self, node_id: int) -> None:
        self.view.webRemoveNode(node_id)

    @QtCore.Slot(int)
    def addParent(self, node_id: int) -> None:
        self.view.webAddParent(int(node_id))

    @QtCore.Slot(int)
    def addChild(self, node_id: int) -> None:
        self.view.webAddChild(int(node_id))

    @QtCore.Slot(int, bool)
    def duplicate(self, node_id: int, duplicate_as_child) -> None:
        self.view.webDuplicate(int(node_id), duplicate_as_child)

    @QtCore.Slot(int)
    def unlink(self, node_id: int) -> None:
        self.view.webUnlink(int(node_id))

    @QtCore.Slot(int)
    def link(self, node_id: int) -> None:
        self.view.webLink(int(node_id))

    @QtCore.Slot(int)
    def nodeJumpToTarget(self, node_id: int) -> None:
        self.view.webNodeJumpToTarget(node_id)

    @QtCore.Slot(int)
    def displaySharedReferences(self, node_id: int) -> None:
        self.view.webDisplaySharedReferences(node_id)


class FlowchartWebView(QWebEngineView):
    fileDropped = QtCore.Signal(str)
    nodeDropped = QtCore.Signal(LMS_NodeType, object)

    def dragEnterEvent(self, event: QtGui.QDragEnterEvent, /) -> None:
        if event.mimeData().hasFormat(NODE_MIME) or event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            super().dragEnterEvent(event)

    def dragMoveEvent(self, event: QtGui.QDragEnterEvent, /) -> None:
        if event.mimeData().hasFormat(NODE_MIME):
            node_type = LMS_NodeType(int.from_bytes(bytes(event.mimeData().data(NODE_MIME))))
            if node_type is not LMS_NodeType.ENTRY:
                self.page().runJavaScript(f"highlightDropTarget({event.position().x()}, {event.position().y()});")
            event.acceptProposedAction()
        elif event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            super().dragMoveEvent(event)

    def dragLeaveEvent(self, event: QtGui.QDragLeaveEvent, /) -> None:
        self.page().runJavaScript("highlightDropTarget(null, null);")
        super().dragLeaveEvent(event)

    def dropEvent(self, event: QtGui.QDragEnterEvent, /) -> None:
        if event.mimeData().hasFormat(NODE_MIME):
            self.page().runJavaScript("highlightDropTarget(null, null);")
            node_type = LMS_NodeType(int.from_bytes(bytes(event.mimeData().data(NODE_MIME))))

            position = event.position()
            self.page().runJavaScript(
                f"getNodeIDAtPoint({position.x()}, {position.y()});",
                lambda node_id: self.nodeDropped.emit(
                    node_type, int(node_id) if isinstance(node_id, (int, float)) else None
                ),
            )
            event.acceptProposedAction()
        elif event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1 and urls[0].isLocalFile():
                self.fileDropped.emit(urls[0].toLocalFile())
                event.acceptProposedAction()
            else:
                event.ignore()
        else:
            super().dropEvent(event)


class FlowchartView(QtWidgets.QWidget):
    selectRequested = QtCore.Signal(int)
    entryAdded = QtCore.Signal(int)
    externalJumpLoadRequested = QtCore.Signal(str, int)

    nodeNameVisibilityChanged = QtCore.Signal(bool)
    nodePropertiesVisibilityChanged = QtCore.Signal(bool)
    compressBranchCasesChanged = QtCore.Signal(bool)

    screenRefreshRateChanged = QtCore.Signal(float)

    # View -> Core
    readySignal = QtCore.Signal()
    reloadedSignal = QtCore.Signal()
    nodeSelected = QtCore.Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.web_object: FlowchartWebObject = None

        self.flow_data: FlowchartData = None
        self.entry_list: EntryList = None

        self.reference_dialog: ReferenceDialog = None

        self.compress_branch_cases: bool = True

        self.view = None
        self.channel = None

        self._queued_node: LMS_BaseNode | None = None

    def initWidgets(self):
        self.web_object = FlowchartWebObject(self)
        self.view = FlowchartWebView(self)
        self.view.setContextMenuPolicy(QtCore.Qt.ContextMenuPolicy.NoContextMenu)

        self.channel = QWebChannel(self)
        self.channel.registerObject("widget", self.web_object)
        self.view.page().setWebChannel(self.channel)

        html_path = os.path.join(
            os.path.dirname(os.path.realpath(__file__)),
            "assets",
            "index.html",
        )
        self.view.setUrl(QtCore.QUrl.fromLocalFile(html_path))
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.view)

    def connectWidgets(self) -> None:
        self.selectRequested.connect(self.web_object.selectRequested)

        self.nodeNameVisibilityChanged.connect(self.web_object.nodeNameVisibilityChanged)
        self.nodePropertiesVisibilityChanged.connect(self.web_object.nodePropertiesVisibilityChanged)

        self.entry_list.selectionModel().currentChanged.connect(self.onEntryPointSelected)
        self.entry_list.entry_node_model.visibilityChanged.connect(self.web_object.flowDataChanged.emit)

        self.flow_data.flowDataChanged.connect(lambda reason: self.web_object.flowDataChanged.emit())
        self.flow_data.fileLoaded.connect(self.web_object.fileLoaded)
        self.reloadedSignal.connect(self.onWebViewReloaded)

    def selectNode(self, node: LMS_BaseNode, queue_selection: bool = False) -> None:
        # Just in case the node is hidden reveal its parent entry
        # We do this by checking if all the entry references are located in hidden_entries
        references = self.flow_data.msbf.get_flowchart_references(node)

        model = self.entry_list.entry_node_model
        if references:
            for entry in references:
                is_hidden = True
                if entry not in model.hidden_entries:
                    is_hidden = False
                    break

            if is_hidden:
                self._queued_node = node
                # We only need 1 flowchart visible so unhide the first one
                model.toggleRowVisibility(model.entries.index(references[0]))
                return

        if queue_selection:
            self._queued_node = node
        else:
            self.selectRequested.emit(node.id)

    def onWebViewReloaded(self):
        if self._queued_node is None:
            return

        node_id = self._queued_node.id
        self.selectRequested.emit(node_id)
        self._queued_node = None

    def onEntryPointSelected(self, selected: QtCore.QModelIndex, _) -> None:
        if not selected.isValid():
            return

        node: LMS_EntryNode = selected.data(QtCore.Qt.ItemDataRole.UserRole)
        self.selectNode(node)

    def onNodeDataChanged(self, node_id: int) -> None:
        self.selectNode(self.flow_data.msbf[node_id], queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webAddNode(self, node_type: LMS_NodeType | None = None) -> None:
        if self.flow_data.msbf is None:
            return

        if (node := get_node(self, self.flow_data.msbf, node_type=node_type)) is None:
            return

        self.selectNode(node, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

        if isinstance(node, LMS_EntryNode):
            index = self.entry_list.entry_node_model.append(node)
            self.entry_list.setCurrentIndex(index)
            self.entry_list.scrollTo(index)

    def webAddParent(self, node_id: int) -> None:
        node = self.flow_data.msbf[node_id]

        if (new := get_node(self, self.flow_data.msbf, allow_jumps=False, allow_entries=False)) is None:
            return

        # Redirect all existing parents to the new node
        for parent in self.flow_data.msbf:
            if parent is new:
                continue

            if isinstance(parent, LMS_BranchNode):
                for case, branch in parent.branches.items():
                    if branch is node:
                        parent.set_branch_case(case, new)
            elif parent.next_node is node:
                parent.set_next_node(new)

        if isinstance(new, LMS_BranchNode):
            new.add_branch(node)
        else:
            new.set_next_node(node)

        self.selectNode(new, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webAddChild(self, node_id: int, node_type: LMS_NodeType | None = None) -> None:
        node = self.flow_data.msbf[node_id]
        next_node = node.next_node

        if (new := get_node(self, self.flow_data.msbf, allow_entries=False, node_type=node_type)) is None:
            return

        node.set_next_node(new)
        if not isinstance(new, (LMS_BranchNode, LMS_JumpNode)):
            new.set_next_node(next_node)

        self.selectNode(new, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webDuplicate(self, node_id: int, duplicate_as_child: bool = False) -> None:
        node = self.flow_data.msbf[node_id]

        match node:
            case LMS_MessageNode():
                new = self.flow_data.msbf.add_message_node(node.label_index, node.msbt_index)
            case LMS_BranchNode():
                if node.definition is not None:
                    new = self.flow_data.msbf.add_branch_node_definition(
                        node.definition.name, **node.parameter_value.to_dict()
                    )
                else:
                    new = self.flow_data.msbf.add_branch_node(
                        node.parameter_type, node.parameter_value, node.condition_id
                    )
                    new.set_case_count(node.case_count)
            case LMS_EventNode():
                if node.definition is not None:
                    new = self.flow_data.msbf.add_event_node_definition(
                        node.definition.name, **node.parameter_value.to_dict()
                    )
                else:
                    new = self.flow_data.msbf.add_event_node(node.parameter_type, node.parameter_value, node.event_id)
            case LMS_JumpNode():
                new = self.flow_data.msbf.add_jump_node(node.msbf_index)
                if node.next_node is not None:
                    new.set_next_node(node.next_node)
                else:
                    new.next_node_id = node.next_node_id

        if duplicate_as_child:
            old_next = node.next_node
            node.set_next_node(new)
            new.set_next_node(old_next)

        self.selectNode(new, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webRemoveNode(self, node_id: int) -> None:
        node = self.flow_data.msbf[node_id]

        answer = QtWidgets.QMessageBox.question(self, "Remove Node", "Are you sure you want to remove this node?")

        if answer != QtWidgets.QMessageBox.StandardButton.Yes:
            return

        self.flow_data.msbf.destroy_node(node)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)
        self.nodeSelected.emit(-1)

    def webRemoveEntry(self, node_id: int) -> None:
        node: LMS_EntryNode = self.flow_data.msbf[node_id]
        flowchart = self.flow_data.msbf.flowchart_names[node]
        answer = QtWidgets.QMessageBox.question(
            self,
            "Remove Node",
            f"Are you sure you want to remove flowchart '{flowchart}'?",
        )

        if answer != QtWidgets.QMessageBox.StandardButton.Yes:
            return

        row = self.entry_list.entry_node_model.entries.index(node)
        self.entry_list.entry_node_model.removeRow(row)

        self.flow_data.msbf.delete_flowchart(flowchart)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)
        self.nodeSelected.emit(-1)

    def webAddCaseToBranch(self, node_id: int, node_type: LMS_NodeType | None = None) -> None:
        node: LMS_BranchNode = self.flow_data.msbf[node_id]

        if node_type is not None:
            case = get_node(self, self.flow_data.msbf, allow_entries=False, node_type=node_type)
        else:
            dialog = NodeDialog(self, self.flow_data)
            if dialog.exec() != QtWidgets.QDialog.DialogCode.Accepted:
                return

            case = dialog.get_node()

        if case is None:
            return

        node.add_branch(case)
        self.selectNode(case, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webAddEndToBranch(self, node_id: int) -> None:
        node: LMS_BranchNode = self.flow_data.msbf[node_id]
        node.add_branch(None)
        self.selectNode(node, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webSetCaseCount(self, node_id: int) -> None:
        node: LMS_BranchNode = self.flow_data.msbf[node_id]

        value, ok = QtWidgets.QInputDialog.getInt(
            self,
            "Case Count",
            "Enter new case count",
            value=node.case_count,
            minValue=0,
            maxValue=LMS_DataType.UINT16.max,
        )
        if not ok or value == node.case_count:
            return

        try:
            node.set_case_count(value)
        except ValueError:
            QtWidgets.QMessageBox.warning(
                self,
                "Error setting case count",
                "You may not truncate the case count with active node references!",
            )
            return

        self.selectNode(node, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webLink(self, node_id: int) -> None:
        node = self.flow_data.msbf[node_id]

        dialog = NodeDialog(self, self.flow_data)
        if dialog.exec() != QtWidgets.QDialog.DialogCode.Accepted:
            return

        to_link = dialog.get_node()

        if to_link is None:
            return

        node.set_next_node(to_link)
        self.selectNode(to_link, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webUnlink(self, node_id: int) -> None:
        node = self.flow_data.msbf[node_id]

        answer = QtWidgets.QMessageBox.question(
            self, "Unlink", "Warning: Unlining may cause graph corruption! Continue?"
        )

        if answer != QtWidgets.QMessageBox.StandardButton.Yes:
            return

        # Sever all the child nodes from the branch
        if isinstance(node, LMS_BranchNode):
            for case in node.branches:
                node.set_branch_case(case, None)
        else:
            node.set_next_node(None)

        self.selectNode(node, queue_selection=True)
        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def webNodeJumpToTarget(self, node_id: int) -> None:
        node: LMS_JumpNode = self.flow_data.msbf[node_id]

        if node.next_node is None:
            return

        # Local jump
        if node.next_node in self.flow_data.msbf.flowchart_names:
            self.selectNode(node.next_node)
        else:
            # External jump (prompt before loading)
            answer = QtWidgets.QMessageBox.question(
                self,
                "External Jump",
                f"Jumping to this target will load '{node.msbf_name}'.\n\n Continue?",
            )

            if answer != QtWidgets.QMessageBox.StandardButton.Yes:
                return

            path = str(self.flow_data.msbf.source_resolver.file_map[node.msbf_name][0].resolve())
            self.externalJumpLoadRequested.emit(path, node.id)

    def webDisplaySharedReferences(self, node_id: int) -> None:
        node = self.flow_data.msbf[node_id]
        references = self.flow_data.msbf.get_flowchart_references(node)

        self.reference_dialog = ReferenceDialog(self.flow_data, references, self)

        def jumpToNode(node_id: int) -> None:
            self.reference_dialog.close()
            self.selectNode(self.flow_data.msbf[node_id])

        self.reference_dialog.node_table.jumpToNodeRequested.connect(jumpToNode)
        self.reference_dialog.exec()
