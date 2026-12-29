import enum

from lms.flowchart.definitions.node import LMS_BaseNode, LMS_BranchNode, LMS_EventNode
from lms.flowchart.definitions.node_type import LMS_NodeType
from lms.flowchart.msbf import MSBF
from lms.message.msbt import MSBT
from lms.titleconfig.config import TitleConfig
from lms.titleconfig.definitions.nodes import NodeConfig
from lms.titleconfig.definitions.project import Project
from PySide6 import QtCore

from msbf_editor.autosave import AutoSaveSystem

NODE_COLORS = {
    LMS_NodeType.MESSAGE: "#99521d",
    LMS_NodeType.BRANCH: "#0a62d6",
    LMS_NodeType.EVENT: "#5a5a5a",
    LMS_NodeType.ENTRY: "#ffffff",
    LMS_NodeType.JUMP: "#ffffff",
}


def format_node_name(node: LMS_BaseNode) -> str:
    if (
        isinstance(node, (LMS_BranchNode, LMS_EventNode))
        and node.definition is not None
    ):
        return f"{node.definition.name} #{node.id}"

    return f"{node.type.name} #{node.id}"


class FlowDataChangeReason(enum.Flag):
    Reset = enum.auto()
    Nodes = enum.auto()
    NodeProperties = enum.auto()


class FlowchartData(QtCore.QObject):
    fileLoaded = QtCore.Signal(MSBF)
    flowDataChanged = QtCore.Signal(FlowDataChangeReason)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.msbf: MSBF = None
        self.msbf_path: str = None
        self.msbt_override: MSBT | None = None
        self.msbt_override_name: str = None

        self.config: TitleConfig = None
        self.node_config: NodeConfig = None
        self.project: Project = None
        self.umsbt_language: str = None

        self.auto_save_system = AutoSaveSystem()
        save = lambda reason: (
            self.auto_save_system.save(self.msbf, self.msbf_path)
            if reason != FlowDataChangeReason.Reset
            else None
        )
        self.flowDataChanged.connect(save)
        self.fileLoaded.connect(lambda: self.auto_save_system.reset())

    def setMSBF(self, msbf: MSBF, project: Project = None) -> None:
        self.msbf = msbf
        self.project = project
        self.flowDataChanged.emit(FlowDataChangeReason.Reset)
        self.fileLoaded.emit(msbf)
