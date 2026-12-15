from enum import IntEnum
from typing import Any

from lms.common.field.lms_datatype import LMS_DataType
from lms.common.field.lms_field import FieldValue, LMS_Field, LMS_FieldMap
from lms.flowchart.definitions.node_type import LMS_NodeParameterType
from PySide6 import QtCore


class EncodedParameterColumn(IntEnum):
    DATATYPE = 0
    VALUE = 1


class DecodedParameterColumn(IntEnum):
    NAME = 0
    DATATYPE = 1
    VALUE = 2


class DecodedParameterModel(QtCore.QAbstractTableModel):
    def __init__(self, *kwargs) -> None:
        super().__init__(*kwargs)
        self.field_map: LMS_FieldMap | None = None
        self.values: dict[str, FieldValue] | None = None

    def flags(
        self, index: QtCore.QModelIndex | QtCore.QPersistentModelIndex, /
    ) -> QtCore.Qt.ItemFlag:
        if not index.isValid():
            return QtCore.Qt.ItemFlag.NoItemFlags

        if index.column() == DecodedParameterColumn.VALUE:
            return super().flags(index) | QtCore.Qt.ItemFlag.ItemIsEditable

        return super().flags(index)

    def rowCount(self, parent) -> int:
        if self.field_map is None:
            return 0

        return len(self.field_map)

    def columnCount(self, parent) -> int:
        return 0 if self.field_map is None else len(DecodedParameterColumn)

    def setParameter(self, field_map: LMS_FieldMap) -> None:
        self.beginResetModel()
        self.field_map = field_map
        self.values = field_map.to_dict()
        self.endResetModel()

    def headerData(self, section: int, orientation, role) -> str | None:
        if role != QtCore.Qt.DisplayRole:
            return None

        if orientation is not QtCore.Qt.Orientation.Horizontal:
            return None

        match section:
            case DecodedParameterColumn.NAME:
                return "Name"
            case DecodedParameterColumn.DATATYPE:
                return "Datatype"
            case DecodedParameterColumn.VALUE:
                return "Value"

        return None

    def setData(
        self, index: QtCore.QModelIndex, value: Any, role: QtCore.Qt.ItemDataRole
    ) -> bool:
        if not index.isValid() or role != QtCore.Qt.ItemDataRole.EditRole:
            return False

        field: LMS_Field = index.data(QtCore.Qt.ItemDataRole.UserRole)

        if field.datatype.builtin_type in (int, float):
            value = field.datatype.builtin_type(value or 0)
        elif field.datatype is LMS_DataType.BOOL:
            value = bool(value)

        if self.values[field.name] == value:
            return False

        self.values[field.name] = value
        self.dataChanged.emit(index, index, [role])
        return True

    def data(self, index: QtCore.QModelIndex, role: QtCore.Qt.ItemDataRole) -> Any:
        if not index.isValid():
            return None

        field = list(self.field_map.fields.values())[index.row()]

        match role:
            case QtCore.Qt.ItemDataRole.DisplayRole:
                match index.column():
                    case DecodedParameterColumn.NAME:
                        return field.name
                    case DecodedParameterColumn.DATATYPE:
                        return field.datatype.name.lower()
                    case DecodedParameterColumn.VALUE:
                        return (
                            None
                            if field.datatype in (LMS_DataType.BOOL, LMS_DataType.ENUM)
                            else self.values[field.name]
                        )
            case QtCore.Qt.ItemDataRole.UserRole:
                return field
            case QtCore.Qt.ItemDataRole.EditRole:
                return self.values[field.name]


class EncodedParameterModel(QtCore.QAbstractTableModel):
    def __init__(self, *kwargs) -> None:
        super().__init__(*kwargs)
        self.parameter: int | str | tuple[int, ...] | None = None
        self.parameter_type: LMS_NodeParameterType = None

    def flags(
        self, index: QtCore.QModelIndex | QtCore.QPersistentModelIndex, /
    ) -> QtCore.Qt.ItemFlag:
        if not index.isValid():
            return QtCore.Qt.ItemFlag.NoItemFlags

        if index.column() == EncodedParameterColumn.VALUE:
            return super().flags(index) | QtCore.Qt.ItemFlag.ItemIsEditable

        return super().flags(index)

    def setParameter(
        self,
        parameter: int | str | tuple[int, ...],
        parameter_type: LMS_NodeParameterType,
    ) -> None:
        self.beginResetModel()
        self.parameter = parameter
        self.parameter_type = parameter_type
        self.endResetModel()

    def headerData(self, section: int, orientation, role) -> str | None:
        if role != QtCore.Qt.DisplayRole:
            return None

        if orientation is not QtCore.Qt.Orientation.Horizontal:
            return None

        if section == EncodedParameterColumn.DATATYPE:
            return "Datatype"
        elif section == EncodedParameterColumn.VALUE:
            return "Value"

    def rowCount(self, parent) -> int:
        if self.parameter is None:
            return 0

        if isinstance(self.parameter, tuple):
            return len(self.parameter)
        else:
            return 1

    def columnCount(self, parent) -> int:
        return 0 if self.parameter is None else len(EncodedParameterColumn)

    def setData(
        self, index: QtCore.QModelIndex, value: Any, role: QtCore.Qt.ItemDataRole
    ) -> bool:
        if not index.isValid() or role != QtCore.Qt.ItemDataRole.EditRole:
            return False

        if str(value) == "" and not isinstance(self.parameter, str):
            value = "0"

        match self.parameter:
            case tuple():
                new = list(self.parameter)
                new[index.row()] = int(value)
                new = tuple(new)
            case int():
                new = int(value)
            case str():
                new = value

        if new == self.parameter:
            return False

        self.parameter = new

        self.dataChanged.emit(index, index, [role])
        return True

    def data(self, index: QtCore.QModelIndex, role: QtCore.Qt.ItemDataRole) -> Any:
        if not index.isValid():
            return None

        match role:
            case QtCore.Qt.ItemDataRole.DisplayRole:
                match index.column():
                    case EncodedParameterColumn.DATATYPE:
                        if isinstance(self.parameter, tuple):
                            return self.parameter_type.sliced_datatype[
                                index.row()
                            ].name.lower()
                        elif isinstance(self.parameter, str):
                            return "string"
                        else:
                            return self.parameter_type.sliced_datatype[0].name.lower()
                    case EncodedParameterColumn.VALUE:
                        if isinstance(self.parameter, tuple):
                            return self.parameter[index.row()]
                        else:
                            return self.parameter
                    case _:
                        return ""
            case QtCore.Qt.ItemDataRole.UserRole:
                return self.parameter, self.parameter_type
            case _:
                return None
