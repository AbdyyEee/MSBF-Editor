from lms.common.field.lms_datatype import LMS_DataType
from lms.common.field.lms_field import LMS_FieldMap
from lms.flowchart.definitions.node import (
    LMS_BaseNode,
    LMS_BranchNode,
    LMS_EventNode,
    LMS_JumpNode,
    LMS_MessageNode,
    get_default_parameter,
)
from lms.flowchart.definitions.node_type import LMS_NodeParameterType
from lms.message.msbt import MSBT
from lms.source_extension import FileExtension
from lms.titleconfig.definitions.nodes import NodeDefinition
from PySide6 import QtCore, QtWidgets
from PySide6Qlementine import TextRole

from msbf_editor.flowchart_data import FlowchartData
from msbf_editor.lms_int_validator import LMS_Validator
from msbf_editor.ui.node_stack_ui import Ui_NodeStack

MAX_HEIGHT = 16777215


MSBF_INDEX_LABEL = (
    "Note: specify an MSBF index for external jumps or explicit declared local jumps. Some games "
    "omit this value for local jumps while others reference the current files index. This is game specific,"
    " understand how your game utilizes jump nodes before modifying jumps."
)

MSBF_DEFINE_LABEL = (
    "Note: specify a target MSBF file for external jumps or explicit declared local jumps. Some games "
    "reference the current file explicit while others leave local jumps without a target. "
    "This is game specific, understand how your game utilizes jump nodes before modifying jumps."
)


class NodeStack(QtWidgets.QStackedWidget):
    nodeDataChanged = QtCore.Signal(int)
    jumpToCaseRequested = QtCore.Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_NodeStack()
        self.ui.setupUi(self)

        self.flow_data: FlowchartData = None
        self.node: LMS_BaseNode = None
        self.preview_msbt: MSBT = None

        self.initWidgets()
        self.connectWidgets()
        self.setValidators()

    def initWidgets(self) -> None:
        self.ui.caseInfoLabel.setRole(TextRole.Caption)
        self.ui.msbfLabel.setRole(TextRole.Caption)

        self.ui.emptyStatePage.setTitle("No node selected")
        self.ui.emptyStatePage.setDescription(
            "Select a node in the flowchart to view and edit its properties."
        )

        for param_type in LMS_NodeParameterType:
            if param_type is LMS_NodeParameterType.NONE:
                continue

            self.ui.branchPTCombo.addItem(param_type.name, param_type)
            self.ui.eventPTCombo.addItem(param_type.name, param_type)

    def connectWidgets(self) -> None:
        self.ui.labelIndexEdit.textEdited.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.msbtIndexEdit.textEdited.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.msbtCombo.activated.connect(self.onMSBTChanged)
        self.ui.labelCombo.activated.connect(self.onLabelChanged)

        self.ui.branchPTCombo.activated.connect(self.onBranchPTChanged)
        self.ui.eventPTCombo.activated.connect(self.onEventPTChanged)
        self.ui.branchParameterTable.parameterDataChanged.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.conditionIDEdit.textEdited.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.branchDefinitionCombo.activated.connect(self.onBranchDefinitionChanged)

        self.ui.eventParameterTable.parameterDataChanged.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.eventIDEdit.textEdited.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.eventDefinitionCombo.activated.connect(self.onEventDefinitionChanged)

        self.ui.msbfCombo.activated.connect(self.onJumpMSBFFileChanged)
        self.ui.msbfIndexEdit.textEdited.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.msbfSwitch.clicked.connect(self.onMSBFSwitchTriggered)
        self.ui.targetCombo.activated.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )
        self.ui.nextNodeIDEdit.textEdited.connect(
            lambda: self.nodeDataChanged.emit(self.node.id)
        )

        self.ui.caseTable.jumpToCaseRequested.connect(self.jumpToCaseRequested)

    def setValidators(self) -> None:
        self.ui.labelIndexEdit.setValidator(
            LMS_Validator(LMS_DataType.UINT16, self.ui.labelIndexEdit)
        )
        self.ui.msbtIndexEdit.setValidator(
            LMS_Validator(LMS_DataType.UINT16, self.ui.msbtIndexEdit)
        )
        self.ui.conditionIDEdit.setValidator(
            LMS_Validator(LMS_DataType.UINT16, self.ui.conditionIDEdit)
        )
        self.ui.eventIDEdit.setValidator(
            LMS_Validator(LMS_DataType.UINT16, self.ui.eventIDEdit)
        )
        self.ui.msbfIndexEdit.setValidator(
            LMS_Validator(LMS_DataType.UINT16, self.ui.msbfIndexEdit)
        )
        self.ui.nextNodeIDEdit.setValidator(
            LMS_Validator(LMS_DataType.UINT16, self.ui.nextNodeIDEdit)
        )

    def setData(self, node: LMS_BaseNode, flow_data: FlowchartData) -> None:
        self.node = node
        self.flow_data = flow_data

        self.setMaximumHeight(MAX_HEIGHT)
        self.setMinimumHeight(0)

        match node:
            case LMS_MessageNode():
                self._setMessageData(node, flow_data)
            case LMS_BranchNode():
                self._setBranchData(node, flow_data)
            case LMS_EventNode():
                self._setEventData(node, flow_data)
            case LMS_JumpNode():
                self._setJumpData(node, flow_data)

    def _setMessageData(self, node: LMS_MessageNode, flow_data: FlowchartData) -> None:
        self.ui.msbtCombo.clear()
        self.ui.labelCombo.clear()

        if node.msbt is not None:
            self.preview_msbt = node.msbt

            self.ui.messageFileContainer.setVisible(True)
            self.ui.messageIndexContainer.setVisible(False)
            self.ui.msbtCombo.setEnabled(not node.uses_msbt_override)

            if not node.uses_msbt_override:
                msbt_sources = flow_data.msbf.source_resolver.map_sources(
                    flow_data.msbf.source_resolver.msbt_extension
                )

                for i, (file, found) in enumerate(msbt_sources.items()):
                    self.ui.msbtCombo.addItem(file)
                    self.ui.msbtCombo.model().item(i).setEnabled(found)

                self.ui.msbtCombo.setCurrentText(node.msbt_name)
            else:
                self.ui.msbtCombo.addItem(flow_data.msbt_override_name)

            self.ui.labelCombo.addItems(entry.name for entry in node.msbt)

            if 0 <= node.label_index < len(node.msbt):
                self.ui.labelCombo.setCurrentText(node.msbt_entry.name)
                self.ui.messageViewer.setText(node.message.text)
            else:
                self.ui.labelCombo.setCurrentIndex(-1)
                self.ui.messageViewer.setText("")
        else:
            self.ui.messageFileContainer.setVisible(False)
            self.ui.messageIndexContainer.setVisible(True)

            self.ui.labelIndexEdit.setText(str(node.label_index))
            self.ui.msbtIndexEdit.setText(str(node.msbt_index))

    def _setBranchData(self, node: LMS_BranchNode, flow_data: FlowchartData) -> None:
        self.ui.conditionIDEdit.setText(str(node.condition_id))
        self.ui.branchPTCombo.setCurrentIndex(node.parameter_type)
        self.ui.branchDefinitionCombo.clear()
        self.ui.branchDefinitionCombo.addItem("<CUSTOM>", None)

        if flow_data.node_config is not None:
            for definition in flow_data.node_config.branch_definitions.values():
                self.ui.branchDefinitionCombo.addItem(definition.name, definition)

        has_definition = node.definition is not None
        self.ui.conditionIDEdit.setEnabled(not has_definition)

        self.ui.branchPTCombo.setEnabled(not has_definition)
        self.ui.branchDefinitionCombo.setEnabled(flow_data.node_config is not None)
        self.ui.branchDefinitionCombo.setCurrentText(
            node.definition.name if has_definition else "<CUSTOM>"
        )

        self.ui.caseTable.setNode(node, flow_data)
        self.ui.branchParameterTable.setNode(node)

    def _setEventData(self, node: LMS_EventNode, flow_data: FlowchartData) -> None:
        self.ui.eventIDEdit.setText(str(node.event_id))
        self.ui.eventPTCombo.setCurrentIndex(node.parameter_type)
        self.ui.eventDefinitionCombo.clear()
        self.ui.eventDefinitionCombo.addItem("<CUSTOM>", None)

        if flow_data.node_config is not None:
            for definition in flow_data.node_config.event_definitions.values():
                self.ui.eventDefinitionCombo.addItem(definition.name, definition)

        has_definition = node.definition is not None
        self.ui.eventIDEdit.setEnabled(not has_definition)
        self.ui.eventPTCombo.setEnabled(not has_definition)
        self.ui.eventDefinitionCombo.setEnabled(flow_data.node_config is not None)
        self.ui.eventDefinitionCombo.setCurrentText(
            node.definition.name if has_definition else "<CUSTOM>"
        )
        self.ui.eventParameterTable.setNode(node)

    def _setJumpData(self, node: LMS_JumpNode, flow_data: FlowchartData) -> None:
        self.ui.msbfCombo.clear()
        self.ui.msbfIndexEdit.clear()
        self.ui.targetCombo.clear()
        self.ui.nextNodeIDEdit.clear()

        define_target = node.msbf_index is not None
        self.ui.msbfSwitch.setChecked(define_target)

        if flow_data.msbf.source_resolver is not None:
            self.ui.msbfLabel.setText(MSBF_DEFINE_LABEL)
            self.ui.jumpFileContainer.setVisible(True)
            self.ui.jumpIndexContainer.setVisible(False)
            self.ui.msbfCombo.setEnabled(define_target)
            self.ui.targetCombo.setEnabled(True)
            self.ui.msbfSwitch.setText("Define target")

            msbf_sources = flow_data.msbf.source_resolver.map_sources(
                FileExtension.MSBF
            )
            for i, (file, found) in enumerate(msbf_sources.items()):
                self.ui.msbfCombo.addItem(file)
                self.ui.msbfCombo.model().item(i).setEnabled(found)

            if define_target and node.msbf is not None:
                self.ui.msbfCombo.setCurrentText(node.msbf_name)
                self.ui.targetCombo.addItems(node.msbf.flowcharts.keys())
                self.ui.targetCombo.setCurrentText(
                    node.msbf.flowchart_names[node.next_node]
                )
            else:
                self.ui.msbfCombo.setCurrentIndex(-1)
                self.ui.targetCombo.addItems(flow_data.msbf.flowcharts.keys())
                self.ui.targetCombo.setCurrentText(
                    flow_data.msbf.flowchart_names[node.next_node]
                )
        else:
            self.ui.msbfLabel.setText(MSBF_INDEX_LABEL)
            self.ui.msbfIndexEdit.setEnabled(define_target)
            self.ui.nextNodeIDEdit.setEnabled(define_target)
            self.ui.targetCombo.setEnabled(not define_target)
            self.ui.msbfSwitch.setText("Specify MSBF index ")

            # Local jump so we can safely add all flowcharts
            if not define_target:
                self.ui.targetCombo.addItems(flow_data.msbf.flowcharts.keys())
                self.ui.targetCombo.setCurrentText(
                    flow_data.msbf.flowchart_names[node.next_node]
                )
            else:
                self.ui.nextNodeIDEdit.setText(str(node.next_node_id))

            self.ui.jumpFileContainer.setVisible(False)
            self.ui.jumpIndexContainer.setVisible(True)
            self.ui.msbfIndexEdit.setText(str(node.msbf_index) if define_target else "")

    def onMSBTChanged(self) -> None:
        msbt_index = self.flow_data.msbf.source_resolver.retrieve_source_index(
            self.ui.msbtCombo.currentText()
        )
        self.preview_msbt = self.flow_data.msbf.source_resolver.resolve_msbt(msbt_index)

        self.ui.labelCombo.clear()
        if self.preview_msbt is not None and len(self.preview_msbt) > 0:
            self.ui.labelCombo.addItems(entry.name for entry in self.preview_msbt)
            self.ui.messageViewer.setText(self.preview_msbt[0].message.text)
        else:
            self.ui.messageViewer.setText("")

        self.nodeDataChanged.emit(self.node.id)

    def onLabelChanged(self, index: int) -> None:
        if self.preview_msbt is not None and 0 <= index < len(self.preview_msbt):
            self.ui.messageViewer.setText(self.preview_msbt[index].message.text)
        else:
            self.ui.messageViewer.setText("")

        self.nodeDataChanged.emit(self.node.id)

    def onBranchDefinitionChanged(self) -> None:
        definition: NodeDefinition | None = self.ui.branchDefinitionCombo.currentData()
        has_definition = definition is not None

        self.ui.branchPTCombo.setEnabled(not has_definition)
        self.ui.conditionIDEdit.setEnabled(not has_definition)

        if definition is not None:
            self.ui.branchPTCombo.setCurrentIndex(definition.parameter_type)
            self.ui.conditionIDEdit.setText(str(definition.id))

            if definition == self.node.definition:
                fields = self.node.parameter_value
            else:
                fields = LMS_FieldMap.create_default_map(
                    definition.parameter_definitions
                )

            self.ui.branchParameterTable.setDecodedParameters(fields)
        else:
            if self.node.definition is None:
                parameter_type = self.node.parameter_type
                parameter = self.node.parameter_value
                self.ui.conditionIDEdit.setText(str(self.node.condition_id))
                self.ui.branchPTCombo.setCurrentIndex(parameter_type)
            else:
                parameter_type = self.ui.branchPTCombo.currentData()
                parameter = get_default_parameter(parameter_type)

            self.ui.branchParameterTable.setEncodedParameters(parameter, parameter_type)

        self.nodeDataChanged.emit(self.node.id)

    def onEventDefinitionChanged(self) -> None:
        definition: NodeDefinition | None = self.ui.eventDefinitionCombo.currentData()
        has_definition = definition is not None

        self.ui.eventPTCombo.setEnabled(not has_definition)
        self.ui.eventIDEdit.setEnabled(not has_definition)

        if definition is not None:
            self.ui.eventPTCombo.setCurrentIndex(definition.parameter_type)
            self.ui.eventIDEdit.setText(str(definition.id))

            if definition == self.node.definition:
                fields = self.node.parameter_value
            else:
                fields = LMS_FieldMap.create_default_map(
                    definition.parameter_definitions
                )

            self.ui.eventParameterTable.setDecodedParameters(fields)
        else:
            if self.node.definition is None:
                parameter_type = self.node.parameter_type
                parameter = self.node.parameter_value
                self.ui.eventIDEdit.setText(str(self.node.event_id))
                self.ui.eventPTCombo.setCurrentIndex(parameter_type)
            else:
                parameter_type = self.ui.eventPTCombo.currentData()
                parameter = get_default_parameter(parameter_type)

            self.ui.eventParameterTable.setEncodedParameters(parameter, parameter_type)

        self.nodeDataChanged.emit(self.node.id)

    def onBranchPTChanged(self) -> None:
        parameter_type: LMS_NodeParameterType = self.ui.branchPTCombo.currentData()
        self.ui.branchParameterTable.encoded_model.setParameter(
            get_default_parameter(parameter_type), parameter_type
        )
        self.nodeDataChanged.emit(self.node.id)

    def onEventPTChanged(self) -> None:
        parameter_type: LMS_NodeParameterType = self.ui.eventPTCombo.currentData()
        self.ui.eventParameterTable.encoded_model.setParameter(
            get_default_parameter(parameter_type), parameter_type
        )
        self.nodeDataChanged.emit(self.node.id)

    def onMSBFSwitchTriggered(self, define_target: bool) -> None:
        self.ui.targetCombo.clear()
        if self.flow_data.msbf.source_resolver is not None:
            self.ui.msbfCombo.setEnabled(define_target)
            self.ui.targetCombo.setEnabled(True)

            if not define_target:
                self.ui.targetCombo.addItems(self.flow_data.msbf.flowcharts.keys())
            elif self.node.msbf is not None:
                self.ui.msbfCombo.setCurrentText(self.node.msbf_name)
                self.ui.targetCombo.addItems(self.node.msbf.flowcharts.keys())
            else:
                self.ui.msbfCombo.setCurrentIndex(-1)
        else:
            self.ui.msbfIndexEdit.setEnabled(define_target)
            self.ui.nextNodeIDEdit.setEnabled(define_target)
            self.ui.targetCombo.setEnabled(not define_target)
            target_msbf = self.flow_data.msbf

            if not define_target:
                self.ui.targetCombo.addItems(target_msbf.flowcharts.keys())

        self.nodeDataChanged.emit(self.node.id)

    def onJumpMSBFFileChanged(self) -> None:
        try:
            self.node.set_msbf_file(self.ui.msbfCombo.currentText())
        except KeyError:
            QtWidgets.QMessageBox.warning(
                self,
                "No Flowcharts",
                "Unable to set the msbf file as there are no flowcharts!",
            )
            return

        self.ui.targetCombo.clear()
        self.ui.targetCombo.addItems(self.node.msbf.flowcharts.keys())
        self.nodeDataChanged.emit(self.node.id)

    def applyChanges(self) -> None:
        match self.node:
            case LMS_MessageNode():
                if self.node.uses_msbt_override:
                    self.node.label_index = self.ui.labelCombo.currentIndex()
                elif self.node.msbt is not None:
                    if (file := self.ui.msbtCombo.currentText()) != self.node.msbt_name:
                        self.node.set_msbt_file(file)

                    self.node.label_index = max(0, self.ui.labelCombo.currentIndex())
                else:
                    self.node.label_index = int(self.ui.labelIndexEdit.text() or 0)
                    self.node.msbt_index = int(self.ui.msbtIndexEdit.text() or 0)
            case LMS_BranchNode():
                definition: NodeDefinition | None = (
                    self.ui.branchDefinitionCombo.currentData()
                )

                if definition is None:
                    self.node.clear_definition()
                    parameter_type: LMS_NodeParameterType = (
                        self.ui.branchPTCombo.currentData()
                    )
                    model = self.ui.branchParameterTable.encoded_model
                    condition_id = int(self.ui.conditionIDEdit.text() or 0)

                    self.node.condition_id = condition_id
                    self.node.set_parameter(model.parameter, parameter_type)
                else:
                    self.node.set_definition(
                        definition,
                        default_cases=True,
                        **self.ui.branchParameterTable.decoded_model.values,
                    )

                self.ui.caseTable.setNode(self.node, self.flow_data)
            case LMS_EventNode():
                definition: NodeDefinition | None = (
                    self.ui.eventDefinitionCombo.currentData()
                )

                if definition is None:
                    self.node.clear_definition()
                    parameter_type: LMS_NodeParameterType = (
                        self.ui.eventPTCombo.currentData()
                    )
                    model = self.ui.eventParameterTable.encoded_model
                    event_id = int(self.ui.eventIDEdit.text() or 0)
                    self.node.event_id = event_id
                    self.node.set_parameter(model.parameter, parameter_type)
                else:
                    self.node.set_definition(
                        definition, **self.ui.eventParameterTable.decoded_model.values
                    )
            case LMS_JumpNode():
                define_target = self.ui.msbfSwitch.isChecked()
                target = self.ui.targetCombo.currentText()

                if self.flow_data.msbf.source_resolver is not None:
                    if define_target:
                        if target:
                            self.node.set_next_node(self.node.msbf.flowcharts[target])
                    else:
                        self.node.msbf_index = None
                        if target:
                            self.node.set_next_node(
                                self.flow_data.msbf.flowcharts[target]
                            )
                else:
                    if define_target:
                        self.node.msbf_index = int(self.ui.msbfIndexEdit.text() or 0)
                        self.node.next_node_id = int(self.ui.nextNodeIDEdit.text() or 0)
                    else:
                        self.node.msbf_index = None

                        if target:
                            self.node.set_next_node(
                                self.flow_data.msbf.flowcharts[target]
                            )
