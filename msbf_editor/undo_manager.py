from lms.flowchart.msbf import MSBF
from lms.flowchart.msbfio import read_msbf, write_msbf
from PySide6 import QtCore

from msbf_editor.flowchart_data import FlowchartData

MAX_HISTORY = 50


def convert_to_stream_id(msbf: MSBF, node_id: int | None) -> int | None:
    return list(msbf.nodes).index(node_id) if node_id in msbf.nodes else None


class UndoManager(QtCore.QObject):
    stateChanged = QtCore.Signal(bool, bool)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.stack: list[tuple[bytes, int | None]] = []
        self.index = -1
        self.last_selected_id: int | None = None

    @property
    def can_undo(self) -> bool:
        return self.index > 0

    @property
    def can_redo(self) -> bool:
        return 0 <= self.index < len(self.stack) - 1

    def undo(self, flow_data: FlowchartData) -> MSBF | None:
        if not self.can_undo:
            return None

        self.index -= 1
        return self.restore_data(flow_data)

    def redo(self, flow_data: FlowchartData) -> MSBF | None:
        if not self.can_redo:
            return None

        self.index += 1
        return self.restore_data(flow_data)

    def add_data(self, msbf: MSBF | None) -> None:
        if msbf is None:
            return

        data = write_msbf(msbf)

        if self.index >= 0 and self.stack[self.index][0] == data:
            return

        self.stack = self.stack[: self.index + 1]
        self.stack.append((data, convert_to_stream_id(msbf, self.last_selected_id)))

        if len(self.stack) > MAX_HISTORY:
            del self.stack[0]

        self.index = len(self.stack) - 1
        self.stateChanged.emit(self.can_undo, self.can_redo)

    def reset_data(self, msbf: MSBF) -> None:
        self.index = -1
        self.last_selected_id = None
        self.stack.clear()

        if msbf is not None:
            self.stack.append((write_msbf(msbf), None))
            self.index = 0

        self.stateChanged.emit(self.can_undo, self.can_redo)

    def update_selected_id(self, msbf: MSBF, last_selected_id: int) -> None:
        self.last_selected_id = last_selected_id

        # Only update the IDs of the latest snapshot so the older ones don't get overwritten
        if self.index < 0 or msbf is None or self.index != len(self.stack) - 1:
            return

        self.stack[self.index] = (
            self.stack[self.index][0],
            convert_to_stream_id(msbf, last_selected_id),
        )

    def restore_data(self, flow_data: FlowchartData) -> MSBF:
        data, last_selected_id = self.stack[self.index]

        msbf = read_msbf(
            data,
            config=flow_data.config,
            node_config=flow_data.node_config,
            project=flow_data.project,
            language=flow_data.umsbt_language,
            stream_name=flow_data.msbf_path,
            msbt_override=flow_data.msbt_override,
            _source_resolver=flow_data.msbf.source_resolver,
        )
        self.stateChanged.emit(self.can_undo, self.can_redo)
        return msbf, last_selected_id
