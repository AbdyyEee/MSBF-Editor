import ctypes
import json
import os
import subprocess
import sys
from collections import Counter
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from urllib.request import urlopen

from lms.fileio.encoding import FileEncoding
from lms.fileio.endian import FileEndian
from lms.flowchart.definitions.node import LMS_EntryNode, LMS_JumpNode
from lms.flowchart.definitions.node_type import LMS_NodeType
from lms.flowchart.msbf import MSBF
from lms.flowchart.msbfio import read_msbf_path, write_msbf_path
from lms.message.msbt import MSBT
from lms.message.msbtio import read_msbt_path
from lms.message.umsbtio import read_umsbt_path
from lms.source_extension import FileExtension
from lms.titleconfig.config import TitleConfig
from lms.titleconfig.definitions.nodes import NodeConfig
from lms.titleconfig.definitions.project import Project
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6Qlementine import QlementineStyle, TextRole, Theme

from msbf_editor.flowchart_data import FlowchartData, FlowDataChangeReason
from msbf_editor.flowchart_view import NODE_MIME, FlowchartView
from msbf_editor.icon_provider import EditorIconProvider
from msbf_editor.paths import open_path
from msbf_editor.settings import Settings, get_settings
from msbf_editor.ui import icons_rc  # noqa: F401
from msbf_editor.ui.main_ui import Ui_MainWindow
from msbf_editor.undo_manager import UndoManager

try:
    __version__ = version("msbf-editor")
except PackageNotFoundError:
    __version__ = "0.0.0"

DEFAULT_WINDOW_WIDTH = 1280
DEFAULT_WINDOW_HEIGHT = 800

INVALID_NODE_ID = -1
STATUSBAR_MESSAGE_MS = 1500
DEFAULT_UPDATE_TIMEOUT = 2.5
MSBF_TAB_PAGE = 0
INFO_TAB_PAGE = 2

MSBF_FILTER = f"Message Flowchart (*{FileExtension.MSBF})"
MSBT_FILTER = f"Message Text (*{FileExtension.MSBT} *{FileExtension.UMSBT})"

APP_NAME = "MSBF Editor"
INTERNAL_NAME = "msbf-editor"
LIBRARY_NAME = "PyLibMS"

GITHUB_URL = "https://github.com/AbdyyEee/MSBF-Editor"
PYPI_URL = f"https://pypi.org/pypi/{INTERNAL_NAME}/json"
PYLIBMS_URL = "https://github.com/AbdyyEee/PyLibMS"
BOTW_URL = "https://github.com/zeldamods/event-editor"

OVERVIEW_GUIDE_URL = "https://github.com/AbdyyEee/MSBF-Editor/blob/main/docs/overview.md"
CONFIG_GUIDE_URL = "https://github.com/AbdyyEee/MSBF-Editor/blob/main/docs/config.md"
PREVIEW_GUIDE_URL = "https://github.com/AbdyyEee/MSBF-Editor/blob/main/docs/preview.md"

APP_ICON_PATH = ":/icons/icons/logo.svg"


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.settings = get_settings()

        self.flow_data: FlowchartData = None
        self.icon_provider: EditorIconProvider = None

        self.msbf_path = None
        self.msbt_override = None

        self.source_path: str | None = None
        self.root_path: str | None = None
        self.unsaved: bool = False

        self.undo_manager = None

        self.files_visible = False
        self.sidebar_visible = False

        self.node_buttons = None

        self.file_collapser = None
        self.sidebar_collapser = None

        self.info_label: QtWidgets.QLabel = None
        self.flowchart_view: FlowchartView = None
        self.file_model: QtWidgets.QFileSystemModel = None
        self.file_tree: QtWidgets.QTreeView = None

        self.initWidgets()
        self.connectWidgets()

    @property
    def msbf_filename(self) -> str:
        return "" if self.msbf_path is None else os.path.basename(self.msbf_path)

    def eventFilter(self, object: QtCore.QObject, event: QtCore.QEvent) -> bool:
        if (
            object in self.node_buttons
            and event.type() == QtCore.QEvent.Type.MouseButtonPress
            and event.button() == QtCore.Qt.MouseButton.LeftButton
        ):
            mime = QtCore.QMimeData()
            mime.setData(NODE_MIME, self.node_buttons[object].to_bytes())

            drag = QtGui.QDrag(object)
            drag.setMimeData(mime)
            drag.setPixmap(object.grab())
            drag.setHotSpot(event.position().toPoint())
            drag.exec(QtCore.Qt.DropAction.CopyAction)
            return True

        return super().eventFilter(object, event)

    def initWidgets(self) -> None:
        self.ui.setupUi(self)
        self.ui.tabWidget.setCurrentIndex(MSBF_TAB_PAGE)

        self.ui.flowchartLabel.setRole(TextRole.H4)
        self.ui.nodeLabel.setRole(TextRole.H4)
        self.ui.flowchartCountLabel.setRole(TextRole.Caption)
        self.ui.dropLabel.setRole(TextRole.Caption)
        self.updateTitleAndActions()

        self.node_buttons = {
            self.ui.messageButton: LMS_NodeType.MESSAGE,
            self.ui.branchButton: LMS_NodeType.BRANCH,
            self.ui.eventButton: LMS_NodeType.EVENT,
            self.ui.entryButton: LMS_NodeType.ENTRY,
            self.ui.jumpButton: LMS_NodeType.JUMP,
        }

        self.ui.messageButton.installEventFilter(self)
        self.ui.branchButton.installEventFilter(self)
        self.ui.eventButton.installEventFilter(self)
        self.ui.entryButton.installEventFilter(self)
        self.ui.jumpButton.installEventFilter(self)

        self.flow_data = FlowchartData()
        self.flowchart_view = self.ui.flowchartView
        self.flowchart_view.entry_list = self.ui.entryList

        url = QtCore.QUrl.fromLocalFile(str(self.flow_data.auto_save_system.get_directory()))
        self.ui.actionOpen_Autosave_Directory.triggered.connect(lambda: QtGui.QDesktopServices.openUrl(url))

        self.undo_manager = UndoManager(self)

        self.file_tree = QtWidgets.QTreeView(self)
        self.setFileModel(self.root_path)
        self.file_model = QtWidgets.QFileSystemModel()

        self.icon_provider = EditorIconProvider()
        self.file_model.setIconProvider(self.icon_provider)
        self.file_model.setNameFilters([f"*{FileExtension.MSBF}"])

        self.ui.fileContainer.setLayout(file_layout := QtWidgets.QVBoxLayout())
        file_layout.setContentsMargins(0, 0, 0, 0)
        file_layout.addWidget(self.file_tree)
        self.file_tree.doubleClicked.connect(self.onFileClicked)

        self.flowchart_view.flow_data = self.flow_data
        self.flowchart_view.initWidgets()
        self.flowchart_view.connectWidgets()

        self.info_label = QtWidgets.QLabel()
        self.info_label.setText("No config loaded  -  No message data")

        self.file_collapser = QtWidgets.QToolButton()
        self.file_collapser.setText("<")

        self.sidebar_collapser = QtWidgets.QToolButton()
        self.sidebar_collapser.setText(">")

        self.statusBar().addWidget(self.file_collapser)
        self.statusBar().addWidget(self.info_label)
        self.statusBar().addPermanentWidget(QtWidgets.QLabel(f"v{__version__}"))
        self.statusBar().addPermanentWidget(self.sidebar_collapser)

        self.file_collapser.clicked.connect(self.onCollapseFilesClicked)
        self.sidebar_collapser.clicked.connect(self.onCollapseSidebarClicked)
        self.ui.tabWidget.currentChanged.connect(self.onTabChanged)

        self.ui.openPathButton.clicked.connect(lambda: open_path(Path(self.msbf_path).parent))
        self.ui.openConfigButton.clicked.connect(
            lambda: open_path(
                self.ui.configWidget.config_model.custom_directory / f"{self.ui.configWidget.config_name}.yaml"
            )
        )
        self.ui.openSourceButton.clicked.connect(lambda: open_path(self.source_path))

        self.initSettings()

    def connectWidgets(self) -> None:
        def set_unsaved_flag():
            self.unsaved = True
            self.updateTitleAndActions()

        self.ui.actionNew.triggered.connect(self.createNewFile)
        self.ui.actionOpen.triggered.connect(lambda: self.setFile())
        self.ui.actionOpen_directory.triggered.connect(lambda: self.setDirectory())
        self.ui.actionSave.triggered.connect(lambda: self.saveFile())
        self.ui.actionSave_as.triggered.connect(lambda: self.saveAs())
        self.ui.actionSet_Source_Path.triggered.connect(self.onSetSourcePathSetTriggered)

        self.undo_manager.stateChanged.connect(self.onUndoStateChanged)
        self.ui.actionUndo.triggered.connect(self.onUndoTriggered)
        self.ui.actionRedo.triggered.connect(self.onRedoTriggered)

        self.flow_data.fileLoaded.connect(self.undo_manager.reset_data)
        self.flow_data.flowDataChanged.connect(
            lambda reason: (
                self.undo_manager.add_data(self.flow_data.msbf) if reason != FlowDataChangeReason.Reset else None
            )
        )
        self.flow_data.flowDataChanged.connect(self.updateFlowchartCount)

        self.ui.actionSet_MSBT_override.triggered.connect(lambda: self.onMBSTOverrideSetTriggered())
        self.ui.actionReset_message_data.triggered.connect(self.onResetMessageDataClicked)
        self.ui.actionShow_Node_Names.triggered.connect(self.onNodeNameVisibilityChanged)
        self.ui.actionShow_Node_Properties.triggered.connect(self.onNodePropertiesVisibilityChanged)
        self.ui.actionCompress_Branch_Cases.triggered.connect(self.onCompressBranchCasesChanged)
        self.ui.actionHigh_Refresh_Rate_Mode.triggered.connect(self.onRefreshRateModeChanged)
        self.ui.actionDisable_Hardware_Acceleration.triggered.connect(self.onHardwareAccelerationChanged)

        self.ui.actionAbout.triggered.connect(self.onAboutTriggered)
        self.ui.actionOverview_guide.triggered.connect(lambda: QtGui.QDesktopServices.openUrl(OVERVIEW_GUIDE_URL))
        self.ui.actionConfig_guide.triggered.connect(lambda: QtGui.QDesktopServices.openUrl(CONFIG_GUIDE_URL))
        self.ui.actionPreviewing_guide.triggered.connect(lambda: QtGui.QDesktopServices.openUrl(PREVIEW_GUIDE_URL))

        unsaved_toggle = lambda reason: set_unsaved_flag() if reason != FlowDataChangeReason.Reset else None
        self.flow_data.flowDataChanged.connect(unsaved_toggle)
        autosave_text = lambda: self.statusBar().showMessage(
            f"Autosaved '{Path(self.msbf_path).name}!", STATUSBAR_MESSAGE_MS
        )
        self.flow_data.auto_save_system.autoSaveSuccessful.connect(autosave_text)
        self.flow_data.flowDataChanged.connect(lambda _: self.ui.nodeWidget.setNodes(self.flow_data))

        self.ui.entryList.entry_node_model.flowchartRenamed.connect(
            lambda: self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Nodes)
        )
        self.ui.entryList.entry_node_model.visibilityChanged.connect(self.updateFlowchartCount)

        self.flowchart_view.nodeSelected.connect(self.onNodeSelected)
        self.flowchart_view.readySignal.connect(self.onViewReady)
        self.flowchart_view.externalJumpLoadRequested.connect(self.onExternalJumpLoadRequested)

        self.ui.nodeWidget.jumpToNodeRequested.connect(self.onJumpToNodeRequested)
        self.ui.nodeEditor.jumpToNodeRequested.connect(self.onJumpToNodeRequested)
        self.ui.nodeEditor.nodeDataChanged.connect(self.flowchart_view.onNodeDataChanged)

        self.flowchart_view.view.nodeDropped.connect(self.onNodeDropped)

        self.ui.configWidget.configUpdated.connect(self.onConfigUpdated)

        self.ui.actionLoad_last_configuration.setEnabled(self.ui.configWidget.hasSavedConfig())
        self.ui.actionLoad_last_configuration.triggered.connect(self.onLoadLastConfigClicked)
        self.flowchart_view.view.fileDropped.connect(self.onPathDropped)

    def initSettings(self) -> None:
        self.ui.actionShow_Node_Names.setChecked(self.settings.value(Settings.SHOW_NAMES, True, type=bool))
        self.ui.actionShow_Node_Properties.setChecked(self.settings.value(Settings.SHOW_PROPERTIES, True, type=bool))
        self.ui.actionCompress_Branch_Cases.setChecked(self.settings.value(Settings.COMPRESS_BRANCHES, True, type=bool))
        self.ui.actionHigh_Refresh_Rate_Mode.setChecked(
            self.settings.value(Settings.HIGH_REFRESH_RATE_MODE, False, type=bool)
        )
        self.ui.actionDisable_Hardware_Acceleration.setChecked(
            self.settings.value(Settings.DISABLE_HARDWARE_ACCELERATION, False, type=bool)
        )

        if (geometry := self.settings.value(Settings.GEOMETRY)) is not None:
            self.restoreGeometry(geometry)
        else:
            self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)

        self.files_visible = self.settings.value(Settings.FILES_VISIBLE, True, type=bool)
        self.sidebar_visible = self.settings.value(Settings.SIDEBAR_VISIBLE, True, type=bool)
        self.ui.fileContainer.setVisible(self.files_visible)
        self.file_collapser.setText("<" if self.files_visible else ">")

        self.ui.sideBar.setVisible(self.sidebar_visible)
        self.sidebar_collapser.setText(">" if self.sidebar_visible else "<")

    def saveSettings(self) -> None:
        self.settings.setValue(Settings.SHOW_NAMES, self.ui.actionShow_Node_Names.isChecked())
        self.settings.setValue(Settings.SHOW_PROPERTIES, self.ui.actionShow_Node_Properties.isChecked())
        self.settings.setValue(Settings.COMPRESS_BRANCHES, self.ui.actionCompress_Branch_Cases.isChecked())
        self.settings.setValue(
            Settings.HIGH_REFRESH_RATE_MODE,
            self.ui.actionHigh_Refresh_Rate_Mode.isChecked(),
        )
        self.settings.setValue(
            Settings.DISABLE_HARDWARE_ACCELERATION,
            self.ui.actionDisable_Hardware_Acceleration.isChecked(),
        )
        self.settings.setValue(Settings.GEOMETRY, self.saveGeometry())
        self.settings.setValue(Settings.FILES_VISIBLE, self.files_visible)
        self.settings.setValue(Settings.SIDEBAR_VISIBLE, self.sidebar_visible)

    @property
    def has_file(self) -> bool:
        return self.flow_data is not None and self.flow_data.msbf is not None

    def onViewReady(self) -> None:
        self.statusBar().clearMessage()
        self.centralWidget().setHidden(False)
        self.onNodeNameVisibilityChanged()
        self.onNodePropertiesVisibilityChanged()
        self.onCompressBranchCasesChanged()

    def createNewFile(self) -> None:
        if self.unsaved and not self.promptUnsavedChanges():
            return

        msbf_path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "New MSBF",
            filter=MSBF_FILTER,
            dir="untitled.msbf",
        )

        if not msbf_path:
            return

        if not msbf_path.endswith(FileExtension.MSBF):
            msbf_path += FileExtension.MSBF

        endian_string, ok = QtWidgets.QInputDialog.getItem(
            self, "Endianness", "Select endian:", ["LITTLE", "BIG"], editable=False
        )
        if not ok:
            return

        encodings = ["UTF-8", "UTF-16", "UTF-32"]
        encoding_string, ok = QtWidgets.QInputDialog.getItem(
            self, "Encoding", "Select encoding:", encodings, editable=False
        )
        if not ok:
            return

        endian = FileEndian.LITTLE if endian_string == "LITTLE" else FileEndian.BIG
        encoding = FileEncoding(encodings.index(encoding_string))

        msbf = MSBF.new(
            endian=endian,
            encoding=encoding,
            config=self.flow_data.config,
            project=self.flow_data.project,
            node_config=self.flow_data.node_config,
            message_root=self.source_path,
            language=self.flow_data.umsbt_language,
            msbt_override=self.msbt_override,
        )

        self.loadMSBF(msbf, msbf_path)
        self.saveFile(msbf_path)

    def setFile(self, path: str | None = None, msbt_override: MSBT | None = None) -> None:
        if self.unsaved and not self.promptUnsavedChanges():
            return

        msbf_path = path
        if msbf_path is None:
            msbf_path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Open MSBF File", filter=MSBF_FILTER)

            if not msbf_path:
                return

        self.msbt_override = msbt_override
        self.flow_data.msbt_override = msbt_override

        try:
            if msbt_override:
                msbf = read_msbf_path(
                    msbf_path,
                    config=self.flow_data.config,
                    project=self.flow_data.project,
                    node_config=self.flow_data.node_config,
                    msbt_override=msbt_override,
                    language=self.flow_data.umsbt_language,
                )
            else:
                msbf = read_msbf_path(
                    msbf_path,
                    config=self.flow_data.config,
                    project=self.flow_data.project,
                    node_config=self.flow_data.node_config,
                    message_root=self.source_path,
                    language=self.flow_data.umsbt_language,
                )
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error Occurred",
                f"An error occurred reading the MSBF file\n\n{e}",
            )
            return

        self.loadMSBF(msbf, msbf_path)

    def loadMSBF(self, msbf: MSBF, path: str) -> None:
        self.ui.nodeEditor.setDefaultPage()
        self.unsaved = False

        self.msbf_path = path
        self.flow_data.msbf_path = path
        self.flow_data.msbf = msbf

        self.statusBar().clearMessage()
        self.statusBar().showMessage(f"Loaded: {self.msbf_filename}", STATUSBAR_MESSAGE_MS)

        self.ui.entryList.setNodes(msbf)
        self.flow_data.setMSBF(msbf, self.flow_data.project)
        self.ui.nodeWidget.setNodes(self.flow_data)

        self.updateTitleAndActions()

    def saveFile(self, path: str | None = None) -> None:
        if not self.has_file:
            return

        try:
            if path:
                write_msbf_path(path, self.flow_data.msbf)
                self.msbf_path = path
                self.flow_data.msbf_path = path
            else:
                write_msbf_path(self.msbf_path, self.flow_data.msbf)
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error Occurred",
                f"An error occurred writing the MSBF file. \n\n{e}",
            )
            return

        self.unsaved = False
        self.updateTitleAndActions()
        self.statusBar().showMessage("Saved!", STATUSBAR_MESSAGE_MS)

    def saveAs(self) -> None:
        if not self.has_file:
            return

        new_path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Save as...", filter=MSBF_FILTER, dir=self.msbf_filename
        )

        if not new_path:
            return

        self.saveFile(new_path)
        self.setFileModel(self.root_path)

    def setDirectory(self, directory: str | None = None) -> None:
        root_path = directory

        if root_path is None:
            root_path = QtWidgets.QFileDialog.getExistingDirectory(self, "Open a directory")

            if not root_path:
                return

        self.setFileModel(root_path)

    def onFileClicked(self, index: QtCore.QModelIndex) -> None:
        if self.file_model.isDir(index):
            return

        self.setFile(self.file_model.filePath(index))

    def setFileModel(self, path: str | None) -> None:
        self.file_model = QtWidgets.QFileSystemModel()
        self.file_model.setIconProvider(self.icon_provider)
        self.file_model.setNameFilters([f"*{FileExtension.MSBF}"])

        if path is not None:
            self.file_tree.setModel(self.file_model)
            self.file_tree.setRootIndex(self.file_model.setRootPath(path))
        else:
            self.file_tree.setModel(None)

        self.root_path = path

        # Hide all columns except for filenames (column 0)
        for i in range(1, self.file_model.columnCount()):
            self.file_tree.hideColumn(i)

    def onConfigUpdated(
        self,
        config: TitleConfig | None,
        project: Project | None,
        node_config: NodeConfig | None,
        language: str,
    ) -> None:
        self.flow_data.config = config
        self.flow_data.project = project
        self.flow_data.node_config = node_config
        self.flow_data.umsbt_language = language

        if self.has_file:
            self.setFile(self.msbf_path, self.msbt_override)

        self.settings.setValue(
            f"{Settings.SAVED_CONFIGS}/sourcePath",
            self.source_path,
        )

        if config is None:
            self.ui.actionLoad_last_configuration.setEnabled(self.ui.configWidget.hasSavedConfig())

        self.setInfoData()

    def onLoadLastConfigClicked(self) -> None:
        self.ui.actionLoad_last_configuration.setEnabled(False)
        self.source_path = self.settings.value(f"{Settings.SAVED_CONFIGS}/sourcePath") or None
        self.ui.actionReset_message_data.setEnabled(self.source_path is not None)

        self.ui.configWidget.loadSavedConfig()

    def onUndoTriggered(self) -> None:
        focus = QtWidgets.QApplication.focusWidget()
        if isinstance(focus, QtWidgets.QLineEdit):
            focus.undo()
            return

        if (data := self.undo_manager.undo(self.flow_data)) is not None:
            self.setSnapshot(*data)
            self.statusBar().showMessage("Undid!", STATUSBAR_MESSAGE_MS)

    def onRedoTriggered(self) -> None:
        focus = QtWidgets.QApplication.focusWidget()
        if isinstance(focus, QtWidgets.QLineEdit):
            focus.redo()
            return

        if (data := self.undo_manager.redo(self.flow_data)) is not None:
            self.setSnapshot(*data)
            self.statusBar().showMessage("Redid!", STATUSBAR_MESSAGE_MS)

    def onUndoStateChanged(self, can_undo: bool, can_redo: bool) -> None:
        self.ui.actionUndo.setEnabled(can_undo)
        self.ui.actionRedo.setEnabled(can_redo)

    def setSnapshot(self, msbf: MSBF, last_selected_id: int) -> None:
        # Store the names of the entry nodes that are hidden since their objects change after snapshots
        hidden_names = {
            self.flow_data.msbf.flowchart_names[entry] for entry in self.ui.entryList.entry_node_model.hidden_entries
        }

        self.flow_data.msbf = msbf
        self.ui.nodeEditor.setDefaultPage()
        self.ui.entryList.setNodes(msbf, hidden_names)
        self.ui.nodeWidget.setNodes(self.flow_data)

        self.unsaved = True
        self.updateTitleAndActions()

        if last_selected_id in msbf.nodes:
            self.flowchart_view.selectNode(msbf[last_selected_id], queue_selection=True)
        else:
            self.flowchart_view.queued_node = None

        self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Reset)
        self.setInfoData()

    def onSetSourcePathSetTriggered(self) -> None:
        warning = "Warning: a project must be loaded in order to auto-detect MSBT/MSBF file references\n\nSetting the wrong path may cause problems!"
        QtWidgets.QMessageBox.warning(self, "Warning", warning)

        source_path = QtWidgets.QFileDialog.getExistingDirectory(self, "Open a directory")

        if not source_path:
            return

        self.source_path = source_path

        if self.has_file:
            self.setFile(self.msbf_path, self.msbt_override)

        self.ui.actionReset_message_data.setEnabled(True)

        self.settings.setValue(
            f"{Settings.SAVED_CONFIGS}/sourcePath",
            self.source_path,
        )

        self.setInfoData()

    def onMBSTOverrideSetTriggered(self, msbt_path: str | None = None):
        warning = "Warning: all message nodes will utilize the MSBT selected. Only utilize MSBT override when you are sure every message node utilizes a single MSBT, otherwise issues may arise."

        if msbt_path is None:
            QtWidgets.QMessageBox.warning(self, "Warning", warning)
            msbt_path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Open MSBT File", filter=MSBT_FILTER)

            if not msbt_path:
                return
        else:
            answer = QtWidgets.QMessageBox.question(
                self, "MSBT Override", f"Set {Path(msbt_path).name} as MSBT override?\n\n{warning}"
            )

            if answer != QtWidgets.QMessageBox.StandardButton.Yes:
                return

        try:
            if Path(msbt_path).suffix.lower() == FileExtension.UMSBT:
                umsbt_languages = None
                if self.flow_data.config and self.flow_data.umsbt_language:
                    for languages in self.flow_data.config.umsbt_languages.values():
                        if self.flow_data.umsbt_language in languages:
                            umsbt_languages = languages
                            break

                umsbt = read_umsbt_path(
                    msbt_path,
                    project=self.flow_data.project,
                    umsbt_languages=umsbt_languages,
                )

                selected_msbt, ok = QtWidgets.QInputDialog.getItem(
                    self,
                    "Select MSBT",
                    "Choose a MSBT from this file: ",
                    list(umsbt.file_map.keys()),
                    editable=False,
                )
                if not ok:
                    return

                msbt = umsbt[selected_msbt]
                self.flow_data.msbt_override_name = f"{Path(msbt_path).stem}_{selected_msbt}"
            else:
                msbt = read_msbt_path(msbt_path, project=self.flow_data.project)
                self.flow_data.msbt_override_name = Path(msbt_path).name
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error Occurred",
                f"An error occurred reading the MSBT file\n\n{e}",
            )
            return

        self.ui.actionReset_message_data.setEnabled(True)

        self.msbt_override = msbt
        self.flow_data.msbt_override = msbt

        if self.has_file:
            self.setFile(self.msbf_path, msbt_override=msbt)

        self.setInfoData()

    def onResetMessageDataClicked(self) -> None:
        self.msbt_override = None
        self.flow_data.msbt_override = None
        self.source_path = None
        self.flow_data.msbt_override_name = None

        if self.has_file:
            self.setFile(self.msbf_path)

        self.ui.actionReset_message_data.setEnabled(False)
        self.setInfoData()

    def onCollapseFilesClicked(self) -> None:
        self.files_visible = not self.files_visible
        self.ui.fileContainer.setVisible(self.files_visible)
        self.file_collapser.setText("<" if self.files_visible else ">")

    def onCollapseSidebarClicked(self) -> None:
        self.sidebar_visible = not self.sidebar_visible
        self.ui.sideBar.setVisible(self.sidebar_visible)
        self.sidebar_collapser.setText(">" if self.sidebar_visible else "<")

    def onNodeNameVisibilityChanged(self) -> None:
        self.flowchart_view.nodeNameVisibilityChanged.emit(self.ui.actionShow_Node_Names.isChecked())

    def onNodePropertiesVisibilityChanged(self) -> None:
        self.flowchart_view.nodePropertiesVisibilityChanged.emit(self.ui.actionShow_Node_Properties.isChecked())

    def onCompressBranchCasesChanged(self) -> None:
        self.flowchart_view.compress_branch_cases = self.ui.actionCompress_Branch_Cases.isChecked()
        if self.has_file:
            self.flow_data.flowDataChanged.emit(FlowDataChangeReason.Reset)

    def onRefreshRateModeChanged(self) -> None:
        if not self.ui.actionHigh_Refresh_Rate_Mode.isChecked():
            return

        answer = QtWidgets.QMessageBox.question(
            self,
            "Refresh Rate",
            "This setting unlocks the refresh rate for the renderer. This may cause instability and consume more battery."
            "\n\nChanges will be applied the next time the application is booted.",
        )

        if answer != QtWidgets.QMessageBox.StandardButton.Yes:
            self.ui.actionHigh_Refresh_Rate_Mode.setChecked(False)
            return

    def onHardwareAccelerationChanged(self) -> None:
        if not self.ui.actionDisable_Hardware_Acceleration.isChecked():
            return

        answer = QtWidgets.QMessageBox.question(
            self,
            "Hardware Acceleration",
            "This setting pushes rendering on the CPU, it may cause lag."
            "\n\nChanges will be applied the next time the application is booted.",
        )

        if answer != QtWidgets.QMessageBox.StandardButton.Yes:
            self.ui.actionDisable_Hardware_Acceleration.setChecked(False)
            return

    def onAboutTriggered(self) -> None:
        QtWidgets.QMessageBox.about(
            self,
            f"About {APP_NAME}",
            f"<h2>{APP_NAME}</h2>"
            f"<p>A visual editor for revision 3 of the Nintendo MSBF file format.</p>"
            f"<p><b>GitHub:</b> <a href='{GITHUB_URL}'>{APP_NAME}</a></p>"
            f"<p><b>Main library:</b> <a href='{PYLIBMS_URL}'>{LIBRARY_NAME}</a></p>"
            f"<p><b>Based on:</b> <a href='{BOTW_URL}'>BOTW Event Editor</a></p>"
            f"<p><small>Version: {__version__}, By AbdyyEee</small></p>",
        )

    def onTabChanged(self) -> None:
        is_msbf = self.ui.tabWidget.currentIndex() == MSBF_TAB_PAGE
        self.file_collapser.setVisible(is_msbf)
        self.sidebar_collapser.setVisible(is_msbf)
        margin = (0, 0, 0, 0) if is_msbf else (9, 0, 0, 0)
        self.info_label.setContentsMargins(*margin)

        if self.ui.tabWidget.currentIndex() == INFO_TAB_PAGE:
            self.setInfoData()

    def setInfoData(self) -> None:
        self.ui.configEdit.setText(self.ui.configWidget.config_name or "")
        self.ui.openConfigButton.setEnabled(self.flow_data.config is not None)
        self.ui.sourcePathEdit.setText(self.source_path or "")
        self.ui.openSourceButton.setEnabled(self.source_path is not None)
        self.ui.overrideEdit.setText(self.flow_data.msbt_override_name or "")
        self.ui.openPathButton.setEnabled(self.msbf_path is not None)

        label_parts = [self.ui.configWidget.getLoadedConfigLabel()]
        if self.flow_data.msbt_override is not None:
            label_parts.append(f"Override: {self.flow_data.msbt_override_name}")
        elif self.source_path is not None:
            label_parts.append(f"Sources: {Path(self.source_path).name}")
        else:
            label_parts.append("No message data")

        self.info_label.setText("  -  ".join(label_parts))

        if not self.has_file:
            return

        if self.msbf_path is not None:
            self.ui.pathEdit.setText(self.msbf_path)

            size = Path(self.msbf_path).stat().st_size
            formatted_size = QtCore.QLocale().formattedDataSize(
                size, format=QtCore.QLocale.DataSizeFormat.DataSizeTraditionalFormat
            )
            self.ui.sizeEdit.setText(formatted_size)

        self.ui.endianEdit.setText(self.flow_data.msbf.info.endian.name)
        self.ui.encodingEdit.setText(self.flow_data.msbf.info.encoding.name)
        self.ui.versionEdit.setText(str(self.flow_data.msbf.info.version))

        self.ui.flowchartCountEdit.setText(str(len(self.flow_data.msbf.flowcharts)))
        self.ui.nodeCountEdit.setText(str(len(self.flow_data.msbf)))

        count_type = Counter(node.type for node in self.flow_data.msbf)
        self.ui.messageEdit.setText(str(count_type[LMS_NodeType.MESSAGE]))
        self.ui.branchEdit.setText(str(count_type[LMS_NodeType.BRANCH]))
        self.ui.eventEdit.setText(str(count_type[LMS_NodeType.EVENT]))
        self.ui.jumpEdit.setText(str(count_type[LMS_NodeType.JUMP]))

    def onNodeDropped(self, node_type: LMS_NodeType, target_id: int | None) -> None:
        if not self.has_file:
            answer = QtWidgets.QMessageBox.question(self, "New File", "Create a new MSBF file?")
            if answer != QtWidgets.QMessageBox.StandardButton.Yes:
                return

            self.createNewFile()
            if not self.has_file:
                return

        if target_id is None or node_type is LMS_NodeType.ENTRY:
            self.flowchart_view.webAddNode(node_type)
            return

        target = self.flow_data.msbf[target_id]
        match target.type:
            case LMS_NodeType.JUMP:
                self.flowchart_view.webAddNode(node_type)
            case LMS_NodeType.BRANCH:
                self.flowchart_view.webAddCaseToBranch(target_id, node_type)
            case _:
                self.flowchart_view.webAddChild(target_id, node_type)

    def onNodeSelected(self, node_id: int) -> None:
        if node_id == INVALID_NODE_ID:
            self.ui.nodeEditor.setDefaultPage()
            self.undo_manager.update_selected_id(self.flow_data.msbf, None)
            return

        node = self.flow_data.msbf[node_id]

        if isinstance(node, LMS_EntryNode):
            self.ui.nodeEditor.setDefaultPage()
            self.undo_manager.update_selected_id(self.flow_data.msbf, None)
            return

        self.undo_manager.update_selected_id(self.flow_data.msbf, node.id)
        self.ui.nodeEditor.setData(node, self.flow_data)

    def onJumpToNodeRequested(self, node_id: int) -> None:
        self.ui.tabWidget.setCurrentIndex(MSBF_TAB_PAGE)

        node = self.flow_data.msbf[node_id]
        if isinstance(node, LMS_EntryNode):
            for i, entry in enumerate(self.flow_data.msbf.flowcharts):
                if entry == node:
                    index = self.ui.entryList.model().index(i)
                    self.ui.entryList.setCurrentIndex(index)
                    self.ui.entryList.scrollTo(index)
                    break

        self.flowchart_view.selectNode(node)

    def onExternalJumpLoadRequested(self, path: str, node_id: int) -> None:
        node: LMS_JumpNode = self.flow_data.msbf[node_id]

        self.file_tree.clearSelection()

        if self.unsaved and not self.promptUnsavedChanges():
            return

        self.loadMSBF(node.msbf, path)
        self.flowchart_view.selectNode(node.next_node, queue_selection=True)

    def updateTitleAndActions(self) -> None:
        if not self.has_file:
            self.setWindowTitle(APP_NAME)
        else:
            indicator = "*" if self.unsaved else ""
            self.setWindowTitle(f"{indicator}{Path(self.msbf_path).name}")

    def promptUnsavedChanges(self) -> bool:
        answer = QtWidgets.QMessageBox.question(
            self,
            "Unsaved changes",
            "Warning: This file has unsaved changes. Save?",
            QtWidgets.QMessageBox.StandardButton.Save
            | QtWidgets.QMessageBox.StandardButton.Discard
            | QtWidgets.QMessageBox.StandardButton.Cancel,
        )

        match answer:
            case QtWidgets.QMessageBox.StandardButton.Save:
                try:
                    write_msbf_path(self.msbf_path, self.flow_data.msbf)
                except Exception as e:
                    QtWidgets.QMessageBox.critical(self, "Writing Error", f"An error occurred when writing!\n{e}")
                    return False
                return True
            case QtWidgets.QMessageBox.StandardButton.Discard:
                return True
            case QtWidgets.QMessageBox.StandardButton.Cancel:
                return False

        return False

    def onPathDropped(self, file_path: str) -> None:
        path = Path(file_path)
        if path.is_file():
            match path.suffix.lower():
                case FileExtension.MSBF:
                    self.setFile(str(path))
                case FileExtension.MSBT | FileExtension.UMSBT:
                    self.onMBSTOverrideSetTriggered(file_path)
                case _:
                    return
        elif path.is_dir():
            self.setDirectory(file_path)

    def updateFlowchartCount(self) -> None:
        total_flowcharts = len(self.ui.entryList.entry_node_model.entries)
        visible_flowcharts = total_flowcharts - len(self.ui.entryList.entry_node_model.hidden_entries)

        if visible_flowcharts < total_flowcharts:
            self.ui.flowchartCountLabel.setText(f"[{visible_flowcharts}/{total_flowcharts}]")
        else:
            self.ui.flowchartCountLabel.setText(f"[{total_flowcharts}]")

    def closeEvent(self, event: QtGui.QCloseEvent, /) -> None:
        if self.unsaved and not self.promptUnsavedChanges():
            event.ignore()
            return

        self.saveSettings()
        event.accept()

    def dragEnterEvent(self, e):
        if e.mimeData().hasUrls():
            e.accept()
        else:
            e.ignore()

    def dropEvent(self, event: QtGui.QDropEvent):
        if not event.mimeData().hasUrls():
            event.ignore()
            return
        event.accept()

        urls = event.mimeData().urls()
        if len(urls) != 1 or not urls[0].isLocalFile():
            event.ignore()
            return

        self.onPathDropped(urls[0].toLocalFile())
        event.acceptProposedAction()


def check_for_updates() -> None:
    if not sys.stdin or not sys.stdin.isatty():
        return

    try:
        with urlopen(PYPI_URL, timeout=DEFAULT_UPDATE_TIMEOUT) as response:
            latest = json.loads(response.read().decode("utf-8"))["info"]["version"]
    except Exception:
        return

    version_to_tuple = lambda version: tuple(int(value) for value in version.lstrip("v").split("."))

    if version_to_tuple(latest) <= version_to_tuple(__version__):
        return

    answer = input(f"A new version of {APP_NAME} is available. ({__version__} -> {latest}). Update? (y/n) ")

    if answer.strip().lower() in ("y", "yes"):
        if sys.platform == "win32":
            subprocess.Popen(
                f'cmd /c ""{sys.executable}" -m pip install --upgrade {INTERNAL_NAME} '
                f'{LIBRARY_NAME} && echo Update successful! & pause"',
                creationflags=subprocess.CREATE_NEW_CONSOLE,
            )
            sys.exit(0)
        else:
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "pip",
                    "install",
                    "--upgrade",
                    INTERNAL_NAME,
                    LIBRARY_NAME,
                ],
                check=False,
            )

            if result.returncode == 0:
                print("Update successful! Relaunch the app.")
                sys.exit(0)


def main() -> None:
    check_for_updates()
    QtCore.QCoreApplication.setOrganizationName(INTERNAL_NAME)
    QtCore.QCoreApplication.setApplicationName(INTERNAL_NAME)
    QtGui.QGuiApplication.setApplicationDisplayName(APP_NAME)
    QtCore.QSettings.setDefaultFormat(QtCore.QSettings.Format.IniFormat)

    settings = QtCore.QSettings()
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("msbf.editor")

    # Environment variables for disabling hardware acceleration and unlocking refresh rate
    flags = []
    if settings.value(Settings.DISABLE_HARDWARE_ACCELERATION, False, type=bool):
        flags.extend(["--disable-gpu", "--disable-gpu-compositing"])

    if settings.value(Settings.HIGH_REFRESH_RATE_MODE, False, type=bool):
        flags.append("--disable-frame-rate-limit")

    if flags:
        os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = " ".join(flags)

    app = QtWidgets.QApplication(sys.argv)
    app.styleHints().setColorScheme(QtCore.Qt.ColorScheme.Dark)
    app.setWindowIcon(QtGui.QIcon(APP_ICON_PATH))

    style = QlementineStyle(app)
    style.setTheme(Theme.makeDark())
    app.setStyle(style)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
