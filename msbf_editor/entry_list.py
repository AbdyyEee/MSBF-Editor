from lms.flowchart.msbf import MSBF
from PySide6 import QtCore, QtWidgets

from msbf_editor.models.entry_node_model import EntryNodeModel


class EntryVisibilityDelegate(QtWidgets.QStyledItemDelegate):
    def editorEvent(
        self,
        event: QtCore.QEvent,
        model: QtCore.QAbstractItemModel,
        option: QtWidgets.QStyleOptionViewItem,
        index: QtCore.QModelIndex,
    ) -> bool:
        if event.type() != QtCore.QEvent.Type.MouseButtonPress:
            return super().editorEvent(event, model, option, index)

        # Since icon has even width and height size we use option.rect.height()
        # to get the bounding box to detect if we hide the icon or not
        if event.position().x() <= option.rect.left() + option.rect.height():
            model.setData(
                index,
                not bool(index.data(EntryNodeModel.HiddenRole)),
                EntryNodeModel.HiddenRole,
            )
            return True

        return super().editorEvent(event, model, option, index)


class EntryList(QtWidgets.QListView):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.entry_node_model = EntryNodeModel()
        self.setModel(self.entry_node_model)

        self.setItemDelegate(EntryVisibilityDelegate(self))
        self.setContextMenuPolicy(QtCore.Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._showCustomContextMenu)

    def setNodes(self, msbf: MSBF, hidden_names: set[str] | None = None) -> None:
        self.entry_node_model.setNodes(msbf, hidden_names)

    def _showCustomContextMenu(self, pos: QtCore.QPoint) -> None: ...
