from lms.common.field.lms_datatype import LMS_DataType
from lms.common.field.lms_field import FieldValue, LMS_Field, LMS_FieldMap
from lms.flowchart.definitions.node import LMS_BranchNode, LMS_EventNode
from lms.flowchart.definitions.node_type import LMS_NodeParameterType
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtWidgets import QComboBox, QLineEdit
from PySide6Qlementine.PySide6Qlementine import Switch

from msbf_editor.lms_int_validator import LMS_Validator
from msbf_editor.models.parameter_models import (
    DecodedParameterColumn,
    DecodedParameterModel,
    EncodedParameterColumn,
    EncodedParameterModel,
)

# -1 means unlimited
MAX_DECIMALS_DISPLAY = -1


class EncodedValueDelegate(QtWidgets.QStyledItemDelegate):
    def createEditor(self, parent, option, index: QtCore.QModelIndex) -> None:
        if index.column() != EncodedParameterColumn.VALUE:
            return None

        _, parameter_type = index.data(QtCore.Qt.ItemDataRole.UserRole)

        if parameter_type is LMS_NodeParameterType.STRING:
            return QtWidgets.QLineEdit(parent)

        validator = LMS_Validator(parameter_type.sliced_datatype[index.row()], parent)

        line_edit = QtWidgets.QLineEdit(parent)
        line_edit.setValidator(validator)
        return line_edit

    def updateEditorGeometry(
        self,
        editor: QtWidgets.QWidget,
        option: QtWidgets.QStyleOptionViewItem,
        index: QtCore.QModelIndex,
    ) -> None:
        editor.setGeometry(option.rect)

    def setEditorData(
        self,
        widget: QtWidgets.QLineEdit | QtWidgets.QComboBox,
        index: QtCore.QModelIndex,
    ) -> None:
        parameter, _ = index.model().data(index, QtCore.Qt.ItemDataRole.UserRole)

        if isinstance(parameter, tuple):
            widget.setText(str(parameter[index.row()]))
        else:
            widget.setText(str(parameter))


class DecodedValueDelegate(QtWidgets.QStyledItemDelegate):
    def updateEditorGeometry(
        self,
        editor: QtWidgets.QWidget,
        option: QtWidgets.QStyleOptionViewItem,
        index: QtCore.QModelIndex,
    ) -> None:
        editor.setGeometry(option.rect)

    def createEditor(
        self, parent, option, index: QtCore.QModelIndex
    ) -> QLineEdit | QComboBox | Switch:
        if index.column() != DecodedParameterColumn.VALUE:
            return None

        field: LMS_Field = index.data(QtCore.Qt.ItemDataRole.UserRole)

        if field.datatype.builtin_type in (int, float):
            line_edit = QtWidgets.QLineEdit(parent)

            if field.datatype.builtin_type is float:
                validator = QtGui.QDoubleValidator(
                    field.datatype.min,
                    field.datatype.max,
                    MAX_DECIMALS_DISPLAY,
                    line_edit,
                )
            else:
                validator = LMS_Validator(field.datatype, line_edit)

            line_edit.setValidator(validator)
            return line_edit

        match field.datatype:
            case LMS_DataType.ENUM:
                combo = QtWidgets.QComboBox()
                combo.addItems(field.enum_members.values())
                combo.setParent(parent)
                combo.activated.connect(lambda: self.commitData.emit(combo))
                return combo
            case LMS_DataType.BOOL:
                switch = Switch(parent)
                switch.clicked.connect(lambda: self.commitData.emit(switch))
                return switch
            case LMS_DataType.STRING:
                return QtWidgets.QLineEdit(parent)

    def setEditorData(
        self,
        widget: QtWidgets.QLineEdit | QtWidgets.QComboBox | Switch,
        index: QtCore.QModelIndex,
    ) -> None:
        value: FieldValue = index.data(QtCore.Qt.ItemDataRole.EditRole)

        match widget:
            case QtWidgets.QComboBox():
                widget.setCurrentText(value)
            case Switch():
                widget.setChecked(value)
                widget.setText(str(value))
            case _:
                widget.setText(str(value))


class ParameterTable(QtWidgets.QTableView):
    parameterDataChanged = QtCore.Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.horizontalHeader().setSectionResizeMode(
            QtWidgets.QHeaderView.ResizeMode.Stretch
        )

        self.encoded_model = EncodedParameterModel()
        self.encoded_delegate = EncodedValueDelegate(self)
        self.decoded_model = DecodedParameterModel()
        self.decoded_delegate = DecodedValueDelegate(self)

        self.setModel(self.encoded_model)
        self.setItemDelegate(self.encoded_delegate)

        self.encoded_model.dataChanged.connect(self.parameterDataChanged)
        self.decoded_model.dataChanged.connect(self.parameterDataChanged)

    def setNode(self, node: LMS_BranchNode | LMS_EventNode) -> None:
        if node.definition is not None:
            self.setDecodedParameters(node.parameter_value)
        else:
            self.setEncodedParameters(node.parameter_value, node.parameter_type)

    def setDecodedParameters(self, fields: LMS_FieldMap) -> None:
        self.setModel(self.decoded_model)
        self.decoded_model.setParameter(fields)
        self.setItemDelegate(self.decoded_delegate)

        for row, field in enumerate(fields.fields.values()):
            if field.datatype in (LMS_DataType.BOOL, LMS_DataType.ENUM):
                self.openPersistentEditor(
                    self.decoded_model.index(row, DecodedParameterColumn.VALUE)
                )

    def setEncodedParameters(
        self,
        parameter: int | str | tuple[int, ...],
        parameter_type: LMS_NodeParameterType,
    ) -> None:
        self.setModel(self.encoded_model)
        self.encoded_model.setParameter(parameter, parameter_type)
        self.setItemDelegate(self.encoded_delegate)
