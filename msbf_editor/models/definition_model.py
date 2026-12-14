from enum import IntEnum
from typing import Mapping

from PySide6 import QtCore, QtGui

from lms.titleconfig.definitions.nodes import NodeDefinition


class DefinitionColumn(IntEnum):
    NAME = 0
    VALUE = 1


def makeRow(key: str, value: str) -> tuple[QtGui.QStandardItem, QtGui.QStandardItem]:
    return tuple([QtGui.QStandardItem(key), QtGui.QStandardItem(value)])


class DefinitionModel(QtGui.QStandardItemModel):
    def __init__(self, parent: QtCore.QObject | None = None) -> None:
        super().__init__(parent)
        self.setHorizontalHeaderLabels(["Definition", "Value"])

    def setDefinitions(self, definitions: Mapping[int, NodeDefinition]) -> None:
        self.removeRows(0, self.rowCount())

        for node_id, definition in sorted(definitions.items()):
            root = makeRow(
                f"[{node_id}] {definition.name}", definition.parameter_type.name
            )

            if definition.description:
                root[0].appendRow(makeRow("Description", definition.description))

            if definition.parameter_definitions:
                parameter_root = makeRow(
                    "Parameters", f"[{len(definition.parameter_definitions)}]"
                )

                for parameter in definition.parameter_definitions:
                    parameter_row = makeRow(
                        parameter.name, parameter.datatype.name.lower()
                    )

                    if parameter.description:
                        parameter_row[0].appendRow(
                            makeRow("Description", parameter.description)
                        )

                    for i, enum in parameter.enum_members.items():
                        parameter_row[0].appendRow(makeRow(f"[{i}]", enum))

                    parameter_root[0].appendRow(parameter_row)

                root[0].appendRow(parameter_root)

            self.appendRow(root)
