import json
from pathlib import Path
from typing import Any
from urllib.parse import quote

from lms.flowchart.definitions.node_type import LMS_NodeType
from lms.project.msbpio import read_msbp_path
from lms.titleconfig.config import TitleConfig
from lms.titleconfig.definitions.nodes import NodeConfig
from lms.titleconfig.definitions.project import Project
from PySide6 import QtCore, QtGui, QtNetwork, QtWidgets
from PySide6Qlementine import TextRole

from msbf_editor.models.config_model import ConfigMode, ConfigModel
from msbf_editor.models.definition_model import DefinitionModel
from msbf_editor.paths import get_app_data_directory
from msbf_editor.settings import Settings, get_settings
from msbf_editor.ui.config_widget_ui import Ui_ConfigWidget

MSBP_FILTER = "Message Studio Project (*.msbp)"

USER_HEADER = b"MSBF-Editor"
PRESET_API_URL = "https://api.github.com/repos/AbdyyEee/PyLibMS/contents/lms/presets"
PRESET_URL = "https://raw.githubusercontent.com/AbdyyEee/PyLibMS/main/lms/presets"

MINIMUM_PROGRESS_HEIGHT = 100


class PresetDownloader(QtCore.QObject):
    downloadFinished = QtCore.Signal(str)
    downloadFailed = QtCore.Signal(str)
    presetListFetched = QtCore.Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.custom_directory = get_app_data_directory("local")
        self.network_manager = QtNetwork.QNetworkAccessManager(self)

    def fetchPresetList(self) -> None:
        request = QtNetwork.QNetworkRequest(QtCore.QUrl(PRESET_API_URL))
        request.setRawHeader(b"User-Agent", USER_HEADER)
        reply = self.network_manager.get(request)
        reply.finished.connect(lambda: self.onFinishedFetching(reply))

    def downloadPreset(self, game: str) -> None:
        url = f"{PRESET_URL}/{quote(f'{game}.yaml')}"
        reply = self.network_manager.get(QtNetwork.QNetworkRequest(QtCore.QUrl(url)))
        reply.finished.connect(lambda: self.onFinishedRequest(reply, game))

    def onFinishedRequest(self, reply: QtNetwork.QNetworkReply, game: str) -> None:
        try:
            if reply.error() != QtNetwork.QNetworkReply.NetworkError.NoError:
                self.downloadFailed.emit(reply.errorString())
                return
            (self.custom_directory / f"{game}.yaml").write_bytes(bytes(reply.readAll()))
            self.downloadFinished.emit(game)
        finally:
            reply.deleteLater()

    def onFinishedFetching(self, reply: QtNetwork.QNetworkReply) -> None:
        try:
            if reply.error() != QtNetwork.QNetworkReply.NetworkError.NoError:
                self.downloadFailed.emit(reply.errorString())
                return
            entries: list[dict[str, Any]] = json.loads(
                bytes(reply.readAll()).decode("utf-8")
            )
            presets = {Path(entry["name"]).stem: entry["sha"] for entry in entries}
            self.presetListFetched.emit(presets)
        finally:
            reply.deleteLater()


class ConfigWidget(QtWidgets.QWidget):
    configUpdated = QtCore.Signal(object, object, object, object)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_ConfigWidget()
        self.ui.setupUi(self)
        self.settings = get_settings()

        self.config: TitleConfig | None = None
        self.config_name: str | None = None
        self.preset_downloader: PresetDownloader = None
        self.config_model: ConfigModel = None
        self.definition_model: DefinitionModel = None
        self.progress_dialog: QtWidgets.QProgressDialog = None

        self.initWidgets()
        self.connectWidgets()
        self.preset_downloader.fetchPresetList()

    def initWidgets(self) -> None:
        self.ui.configLabel.setRole(TextRole.H4)
        self.ui.projectLabel.setRole(TextRole.H5)
        self.ui.nodeConfigLabel.setRole(TextRole.H5)
        self.ui.languageLabel.setRole(TextRole.H5)
        self.ui.definitionLabel.setRole(TextRole.H5)
        self.ui.loadedLabel.setRole(TextRole.Caption)

        self.ui.configControl.addItem("Preset")
        self.ui.configControl.addItem("Local")
        self.ui.configControl.setItemsShouldExpand(True)

        self.ui.definitionControl.addItem("Branch", itemData=LMS_NodeType.BRANCH)
        self.ui.definitionControl.addItem("Event", itemData=LMS_NodeType.EVENT)
        self.ui.definitionControl.setItemsShouldExpand(True)

        self.preset_downloader = PresetDownloader()

        self.definition_model = DefinitionModel()
        self.ui.definitionTree.setModel(self.definition_model)
        self.ui.definitionTree.header().setSectionResizeMode(
            0, QtWidgets.QHeaderView.ResizeMode.Stretch
        )
        self.ui.definitionTree.header().setSectionResizeMode(
            1, QtWidgets.QHeaderView.ResizeMode.ResizeToContents
        )

        self.ui.applyButton.setEnabled(False)
        self.ui.resetButton.setEnabled(False)
        self.ui.openDirectoryButton.setEnabled(False)

        self.ui.setButton.clicked.connect(self.onSetButtonClicked)
        self.config_model = ConfigModel()
        self.ui.configList.setModel(self.config_model)

        self.onConfigControlChanged()

    def connectWidgets(self) -> None:
        self.ui.configList.selectionModel().currentChanged.connect(
            self.onConfigSelectionChanged
        )
        self.ui.configControl.currentIndexChanged.connect(self.onConfigControlChanged)
        self.ui.nodeConfigCombo.activated.connect(self.onDefinitionControlChanged)
        self.ui.definitionControl.currentIndexChanged.connect(
            self.onDefinitionControlChanged
        )

        self.ui.applyButton.clicked.connect(self.emitConfigUpdated)
        self.ui.resetButton.clicked.connect(self.onResetButtonClicked)
        self.ui.generateButton.clicked.connect(self.onGenerateButtonClicked)

        self.ui.downloadButton.clicked.connect(self.onDownloadButtonClicked)
        self.preset_downloader.downloadFinished.connect(self.onDownloadFinished)
        self.preset_downloader.downloadFailed.connect(self.onDownloadFailed)
        self.preset_downloader.presetListFetched.connect(self.config_model.setPresets)

        url = QtCore.QUrl.fromLocalFile(str(self.config_model.custom_directory))
        self.ui.openDirectoryButton.clicked.connect(
            lambda: QtGui.QDesktopServices.openUrl(url)
        )

    def getLoadedConfigLabel(self) -> str:
        if self.config_name is None:
            return "No config loaded"

        project_text = self.ui.projectCombo.currentText()
        node_config_text = self.ui.nodeConfigCombo.currentText()

        if project_text and node_config_text:
            suffix = (
                project_text
                if project_text == node_config_text
                else f"{project_text} / {node_config_text}"
            )
        elif project_text or node_config_text:
            suffix = project_text or node_config_text
        else:
            return f"Loaded: {self.config_name}"

        return f"Loaded: {self.config_name} ({suffix})"

    def emitConfigUpdated(self) -> None:
        project: Project | None = self.ui.projectCombo.currentData()
        node_config: NodeConfig | None = self.ui.nodeConfigCombo.currentData()
        umsbt_language: str | None = self.ui.languageCombo.currentData()

        self.settings.setValue(f"{Settings.SAVED_CONFIGS}/name", self.config_name)
        self.settings.setValue(
            f"{Settings.SAVED_CONFIGS}/project", self.ui.projectCombo.currentText()
        )
        self.settings.setValue(
            f"{Settings.SAVED_CONFIGS}/nodeConfig",
            self.ui.nodeConfigCombo.currentText(),
        )
        self.settings.setValue(
            f"{Settings.SAVED_CONFIGS}/umsbtLanguage",
            self.ui.languageCombo.currentText(),
        )

        self.configUpdated.emit(self.config, project, node_config, umsbt_language)

    def loadConfig(
        self,
        config_name: str,
        project_name: str | None = None,
        node_config_name: str | None = None,
        umsbt_language: str | None = None,
    ) -> None:
        path = self.config_model.custom_directory / f"{config_name}.yaml"

        try:
            config = TitleConfig.load_file(path)
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self, "Load Error", f"An error occurred loading the config.\n\n{e}"
            )
            return

        self.ui.projectCombo.clear()
        self.ui.nodeConfigCombo.clear()
        self.definition_model.setDefinitions({})
        self.ui.languageCombo.clear()

        self.config = config
        self.config_name = config_name

        if self.config.projects:
            for name, project in self.config.projects.items():
                if name == "global" and len(self.config.projects) > 1:
                    continue
                self.ui.projectCombo.addItem(name, project)

        if self.config.node_configs:
            for name, node_config in self.config.node_configs.items():
                if name == "global" and len(self.config.node_configs) > 1:
                    continue
                self.ui.nodeConfigCombo.addItem(name, node_config)

        if self.config.umsbt_languages:
            for i, (region, language) in enumerate(self.config.umsbt_languages.items()):
                if i > 0:
                    self.ui.languageCombo.insertSeparator(self.ui.languageCombo.count())
                for usmbt_language in language:
                    self.ui.languageCombo.addItem(
                        f"{region} - {usmbt_language}", usmbt_language
                    )

        if project_name is not None:
            self.ui.projectCombo.setCurrentText(project_name)

        if node_config_name is not None:
            self.ui.nodeConfigCombo.setCurrentText(node_config_name)

        if umsbt_language is not None:
            self.ui.languageCombo.setCurrentText(umsbt_language)

        self.ui.loadedLabel.setText(f"Loaded: {config_name}")
        self.ui.applyButton.setEnabled(True)
        self.ui.resetButton.setEnabled(True)
        self.onDefinitionControlChanged()
        self.emitConfigUpdated()

    def hasSavedConfig(self) -> bool:
        if (
            config_name := self.settings.value(f"{Settings.SAVED_CONFIGS}/name")
        ) is None:
            return False

        return (self.config_model.custom_directory / f"{config_name}.yaml").exists()

    def loadSavedConfig(self) -> None:
        config_name = self.settings.value(f"{Settings.SAVED_CONFIGS}/name") or None

        if config_name is None:
            return

        project_name = self.settings.value(f"{Settings.SAVED_CONFIGS}/project") or None
        node_config_name = (
            self.settings.value(f"{Settings.SAVED_CONFIGS}/nodeConfig") or None
        )
        umsbt_language = (
            self.settings.value(f"{Settings.SAVED_CONFIGS}/umsbtLanguage") or None
        )

        self.loadConfig(config_name, project_name, node_config_name, umsbt_language)

    def onConfigSelectionChanged(self, selected: QtCore.QModelIndex, _) -> None:
        if not selected.isValid():
            self.ui.downloadButton.setText("Download")
            return

        config: str = selected.data(QtCore.Qt.ItemDataRole.UserRole)
        self.ui.downloadButton.setText(
            "Update" if self.config_model.configHasUpdate(config) else "Download"
        )

    def onConfigControlChanged(self) -> None:
        mode = ConfigMode(self.ui.configControl.currentIndex())

        self.ui.openDirectoryButton.setEnabled(mode is ConfigMode.LOCAL)
        self.ui.generateButton.setEnabled(mode is ConfigMode.LOCAL)
        self.ui.setButton.setEnabled(mode is ConfigMode.LOCAL)
        self.ui.downloadButton.setEnabled(not mode is ConfigMode.LOCAL)
        self.config_model.setMode(mode)

    def onDefinitionControlChanged(self) -> None:
        node_type: LMS_NodeType.BRANCH | LMS_NodeType.EVENT = (
            self.ui.definitionControl.currentData()
        )

        if not (node_config := self.ui.nodeConfigCombo.currentData()):
            return

        if node_type == LMS_NodeType.BRANCH:
            self.definition_model.setDefinitions(node_config.branch_definitions)
        elif node_type == LMS_NodeType.EVENT:
            self.definition_model.setDefinitions(node_config.event_definitions)

    def onDownloadButtonClicked(self) -> None:
        if not (index := self.ui.configList.currentIndex()).isValid():
            return

        config_name: str = index.data(QtCore.Qt.ItemDataRole.UserRole)
        self.ui.downloadButton.setEnabled(False)

        self.progress_dialog = QtWidgets.QProgressDialog(
            f"Downloading {config_name}...", None, 0, 0, self
        )
        self.progress_dialog.setWindowTitle("Downloading")
        self.progress_dialog.setMinimumDuration(0)
        self.progress_dialog.setMinimumHeight(MINIMUM_PROGRESS_HEIGHT)
        self.progress_dialog.show()

        self.preset_downloader.downloadPreset(config_name)

    def onDownloadFinished(self, game: str) -> None:
        if self.progress_dialog is not None:
            self.progress_dialog.close()

        self.ui.downloadButton.setEnabled(True)

        if (sha := self.config_model.remote_shas.get(game)) is not None:
            self.settings.setValue(f"{Settings.PRESET_SHAS}/{game}", sha)

        self.config_model.setMode(ConfigMode.LOCAL)
        self.ui.configControl.setCurrentIndex(ConfigMode.LOCAL)

        QtWidgets.QMessageBox.information(
            self, "Config Downloaded", f"Config '{game}' downloaded successfully!"
        )

    def onDownloadFailed(self, error: str) -> None:
        if self.progress_dialog is not None:
            self.progress_dialog.close()

        self.ui.downloadButton.setEnabled(True)
        QtWidgets.QMessageBox.information(
            self, "Download Failed", f"Download failed.\n\n{error}"
        )

    def onResetButtonClicked(self) -> None:
        self.config = None
        self.config_name = None

        self.ui.projectCombo.clear()
        self.ui.nodeConfigCombo.clear()
        self.ui.languageCombo.clear()
        self.definition_model.setDefinitions({})

        self.ui.loadedLabel.setText("No config loaded")
        self.ui.applyButton.setEnabled(False)
        self.ui.resetButton.setEnabled(False)

        self.configUpdated.emit(None, None, None, None)

    def onGenerateButtonClicked(self) -> None:
        msbp_path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Open MSBP File", filter=MSBP_FILTER
        )

        if not msbp_path:
            return

        try:
            msbp = read_msbp_path(msbp_path)
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error Occurred",
                f"An error occurred reading the MSBP file\n\n{e}",
            )
            return

        name, ok = QtWidgets.QInputDialog.getText(
            self, "Enter Game", "Enter the game name (will be the config name) "
        )

        if not name or not ok:
            return

        try:
            TitleConfig.generate_file(
                self.config_model.custom_directory / f"{name}.yaml", name, msbp
            )
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self, "Config Error", f"An error occurred generating the config.\n\n{e}"
            )
            return

        self.ui.configControl.setCurrentIndex(ConfigMode.LOCAL)
        self.config_model.setMode(ConfigMode.LOCAL)

    def onSetButtonClicked(self) -> None:
        if not (index := self.ui.configList.currentIndex()).isValid():
            return

        config_name: str = index.data(QtCore.Qt.ItemDataRole.UserRole)
        self.loadConfig(config_name)
