from collections.abc import Mapping

from lms.common.field.lms_datatype import LMS_DataType
from lms.flowchart.definitions.node import LMS_BaseNode
from lms.flowchart.definitions.node_type import LMS_NodeParameterType, LMS_NodeType
from lms.flowchart.msbf import MSBF
from lms.source_extension import FileExtension
from lms.titleconfig.definitions.nodes import NodeDefinition
from PySide6 import QtCore, QtWidgets
from PySide6Qlementine import TextRole

from msbf_editor.flowchart_data import FlowchartData, FlowDataChangeReason
from msbf_editor.lms_int_validator import LMS_Validator
from msbf_editor.node_table import NodeTable
from msbf_editor.ui.node_widget_ui import Ui_NodeWidget

DEFAULT_DIALOG_WIDTH = 800
DEFAULT_DIALOG_HEIGHT = 500


def get_node(
    parent: QtWidgets.QWidget,
    msbf: MSBF,
    allow_jumps: bool = True,
    allow_entries: bool = True,
    node_type: LMS_NodeType | None = None,
) -> LMS_BaseNode | None:

    if node_type is None:
        dialog = NodeTypeChooserDialog(parent, allow_jumps, allow_entries)
        if dialog.exec() != QtWidgets.QDialog.DialogCode.Accepted:
            return None
        node_type = dialog.getChoice()

    match node_type:
        case LMS_NodeType.MESSAGE:
            if msbf.source_resolver is not None:
                default_file = None
                for file, found in msbf.source_resolver.map_sources(
                    msbf.source_resolver.msbt_extension
                ).items():
                    if found:
                        default_file = file
                        break

                if default_file is None:
                    QtWidgets.QMessageBox.warning(
                        parent,
                        "Warning",
                        "Could not resolve a default MSBT file. \n\nDefaulting to raw values",
                    )
                    node = msbf.add_message_node(0)
                else:
                    node = msbf.add_message_node_msbt(default_file)
            else:
                # MSBT overrides are accounted for automatically in the function that adds the node
                node = msbf.add_message_node(0)
        case LMS_NodeType.BRANCH:
            node = msbf.add_branch_node(LMS_NodeParameterType.PARAM_32_0, 0, 0)
        case LMS_NodeType.EVENT:
            node = msbf.add_event_node(LMS_NodeParameterType.PARAM_32_0, 0, 0)
        case LMS_NodeType.ENTRY:
            flowchart_name, ok = QtWidgets.QInputDialog.getText(
                parent, "Name", "Enter flowchart name:"
            )

            if not ok or not flowchart_name:
                return None

            try:
                node = msbf.add_flowchart(flowchart_name)
            except KeyError:
                QtWidgets.QMessageBox.critical(
                    parent, "Flowchart Exists", "This flowchart already exists!"
                )
                return None

        case LMS_NodeType.JUMP:
            if msbf.source_resolver is not None:
                default_file = None
                for file, found in msbf.source_resolver.map_sources(
                    FileExtension.MSBF
                ).items():
                    if found:
                        default_file = file
                        break

                if default_file is None:
                    QtWidgets.QMessageBox.warning(
                        parent,
                        "Warning",
                        "Could not resolve a default MSBF file. \n\nDefaulting to raw values",
                    )
                    node = msbf.add_jump_node(0)
                else:
                    node = msbf.add_jump_node_file(default_file)
            else:
                if not (flowcharts := list(msbf.flowcharts.keys())):
                    return

                default_flowchart = flowcharts[0]
                node = msbf.add_jump_node(None, default_flowchart)

    return node


class NodeTypeChooserDialog(QtWidgets.QDialog):
    def __init__(
        self, parent, allow_jumps: bool = True, allow_entries: bool = True
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("Choose a node type")

        layout = QtWidgets.QVBoxLayout(self)

        self.rbutton_group = QtWidgets.QButtonGroup()
        message_rbutton = QtWidgets.QRadioButton("Message")
        message_rbutton.setChecked(True)
        branch_rbutton = QtWidgets.QRadioButton("Branch")
        event_rbutton = QtWidgets.QRadioButton("Event")
        entry_rbutton = QtWidgets.QRadioButton("Entry")
        jump_rbutton = QtWidgets.QRadioButton("Jump")

        button_box = QtWidgets.QDialogButtonBox(
            QtWidgets.QDialogButtonBox.Ok | QtWidgets.QDialogButtonBox.Cancel
        )
        self.rbutton_group.addButton(message_rbutton, LMS_NodeType.MESSAGE)
        layout.addWidget(message_rbutton)
        self.rbutton_group.addButton(branch_rbutton, LMS_NodeType.BRANCH)
        layout.addWidget(branch_rbutton)
        self.rbutton_group.addButton(event_rbutton, LMS_NodeType.EVENT)

        layout.addWidget(event_rbutton)

        if allow_entries:
            self.rbutton_group.addButton(entry_rbutton, LMS_NodeType.ENTRY)
            layout.addWidget(entry_rbutton)

        if allow_jumps:
            self.rbutton_group.addButton(jump_rbutton, LMS_NodeType.JUMP)
            layout.addWidget(jump_rbutton)

        layout.addWidget(button_box)

        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        self.setFixedSize(200, 200)

    def getChoice(self) -> LMS_NodeType:
        return LMS_NodeType(self.rbutton_group.checkedId())


class ReferenceDialog(QtWidgets.QDialog):
    def __init__(
        self, flow_data: FlowchartData, references: tuple[int, ...], parent=None
    ):
        super().__init__(parent)

        self.setWindowTitle(f"{len(references)} Shared References")
        self.resize(DEFAULT_DIALOG_WIDTH, DEFAULT_DIALOG_HEIGHT)

        self.node_table = NodeTable()
        self.node_table.setNodes(flow_data, references)

        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(2, 2, 2, 2)

        layout.addWidget(self.node_table)
        self.setLayout(layout)


# QDialog popup version of NodeWidget
class NodeDialog(QtWidgets.QDialog):
    def __init__(self, parent, flow_data):
        # Passing self causes an instant crash sometimes ? Unsure why...
        # parent.window() works though so if it ain't broke don't fix it
        if parent is not None:
            parent = parent.window()

        super().__init__(parent)

        self.setWindowTitle("Select a Node")
        self.setFixedSize(DEFAULT_DIALOG_WIDTH, DEFAULT_DIALOG_HEIGHT)

        self.node_widget = NodeWidget(allow_entries=False, parent=self)
        self.node_widget.setNodes(flow_data)

        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(2, 2, 2, 2)

        self.button_box = QtWidgets.QDialogButtonBox(
            QtWidgets.QDialogButtonBox.StandardButton.Ok
            | QtWidgets.QDialogButtonBox.StandardButton.Cancel,
            self,
        )

        layout.addWidget(self.node_widget)
        layout.addWidget(self.button_box)
        self.setLayout(layout)

        self.button_box.accepted.connect(self.accept)
        self.button_box.rejected.connect(self.reject)

    def get_node(self) -> LMS_BaseNode | None:
        return self.node_widget.selectedNode()


class NodeWidget(QtWidgets.QWidget):
    jumpToNodeRequested = QtCore.Signal(int)

    def __init__(self, parent=None, allow_entries: bool = True):
        super().__init__(parent)

        self.ui = Ui_NodeWidget()
        self.ui.setupUi(self)

        self.allow_entries = allow_entries
        self.flow_data: FlowchartData | None = None
        self.initWidgets()
        self.connectWidgets()

    def initWidgets(self) -> None:
        self.ui.countLabel.setVisible(False)
        self.ui.countLabel.setRole(TextRole.Caption)
        self.ui.gotoIDEdit.setValidator(
            LMS_Validator(LMS_DataType.UINT16, self.ui.gotoIDEdit)
        )

        node_types = [
            ("All", None),
            ("Message", LMS_NodeType.MESSAGE),
            ("Branch", LMS_NodeType.BRANCH),
            ("Event", LMS_NodeType.EVENT),
            ("Entry", LMS_NodeType.ENTRY),
            ("Jump", LMS_NodeType.JUMP),
        ]

        self.ui.showTypeControl.setItemsShouldExpand(True)
        for name, node_type in node_types:
            self.ui.showTypeControl.addItem(name, itemData=node_type)

        self.ui.showTypeControl.setCurrentIndex(0)

    def connectWidgets(self) -> None:
        self.ui.addNodeButton.clicked.connect(self.onAddNodeButtonClicked)
        self.ui.nodeTable.jumpToNodeRequested.connect(self.jumpToNodeRequested)
        self.ui.gotoIDEdit.editingFinished.connect(self.onGotoIDEditingFinished)
        self.ui.showTypeControl.currentIndexChanged.connect(self.onTypeControlChanged)
        self.ui.definitionCombo.activated.connect(self.onDefinitionComboChanged)

    def selectedNode(self) -> LMS_BaseNode | None:
        index = self.ui.nodeTable.currentIndex()
        return (
            None if not index.isValid() else index.data(QtCore.Qt.ItemDataRole.UserRole)
        )

    def setNodes(self, flow_data: FlowchartData) -> None:
        self.flow_data = flow_data
        self.ui.nodeTable.setNodes(flow_data)
        self.ui.countLabel.setVisible(True)
        self.ui.countLabel.setText(f"Node count: {len(flow_data.msbf)}")
        self.onTypeControlChanged()

    def onTypeControlChanged(self) -> None:
        node_type = self.ui.showTypeControl.currentData()
        self.ui.nodeTable.sortBasedOnType(node_type)

        self.ui.definitionCombo.clear()
        self.ui.nodeTable.sortBasedOnDefinition(None)
        if (
            self.flow_data is not None
            and self.flow_data.node_config is not None
            and node_type
            in (
                LMS_NodeType.BRANCH,
                LMS_NodeType.EVENT,
            )
        ):
            self.ui.definitionCombo.setEnabled(True)
            definitions: Mapping[int, NodeDefinition] = getattr(
                self.flow_data.node_config,
                "branch_definitions"
                if node_type is LMS_NodeType.BRANCH
                else "event_definitions",
            )
            self.ui.definitionCombo.addItem("All")
            for definition in definitions.values():
                self.ui.definitionCombo.addItem(definition.name, definition)
        else:
            self.ui.definitionCombo.setEnabled(False)

    def onDefinitionComboChanged(self) -> None:
        definition: NodeDefinition = self.ui.definitionCombo.currentData()
        self.ui.nodeTable.sortBasedOnDefinition(definition)

    def onAddNodeButtonClicked(self) -> None:
        if self.flow_data is None or self.flow_data.msbf is None:
            return

        if (
            get_node(self, self.flow_data.msbf, allow_entries=self.allow_entries)
            is None
        ):
            return

        self.ui.nodeTable.setNodes(self.flow_data)
        index = self.ui.nodeTable.model().index(len(self.flow_data.msbf) - 1, 0)
        self.ui.nodeTable.setCurrentIndex(index)
        self.ui.nodeTable.scrollTo(index)

        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)

    def onGotoIDEditingFinished(self) -> None:
        if self.flow_data is None or self.flow_data.msbf is None:
            return

        if not (text := self.ui.gotoIDEdit.text()):
            return

        if (node_id := int(text)) not in self.flow_data.msbf.nodes:
            return

        row = self.ui.nodeTable.node_model.nodes.index(self.flow_data.msbf[node_id])
        index = self.ui.nodeTable.proxy.mapFromSource(
            self.ui.nodeTable.proxy.sourceModel().index(row, 0)
        )
        self.ui.nodeTable.setCurrentIndex(index)
        self.ui.nodeTable.scrollTo(index)
