# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import QCoreApplication, QMetaObject, QRect, QSize, Qt
from PySide6.QtGui import QAction, QCursor, QFont, QIcon
from PySide6.QtWidgets import (
    QFormLayout,
    QFrame,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMenu,
    QMenuBar,
    QPushButton,
    QSizePolicy,
    QSpacerItem,
    QStatusBar,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)
from PySide6Qlementine import Label

from msbf_editor.config_widget import ConfigWidget
from msbf_editor.entry_list import EntryList
from msbf_editor.flowchart_view import FlowchartView
from msbf_editor.node_editor import NodeEditor
from msbf_editor.node_widgets import NodeWidget


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1503, 895)
        icon = QIcon()
        icon.addFile(u":/icons/icons/logo.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        self.actionNew = QAction(MainWindow)
        self.actionNew.setObjectName(u"actionNew")
        self.actionOpen = QAction(MainWindow)
        self.actionOpen.setObjectName(u"actionOpen")
        self.actionSave = QAction(MainWindow)
        self.actionSave.setObjectName(u"actionSave")
        self.actionSave_as = QAction(MainWindow)
        self.actionSave_as.setObjectName(u"actionSave_as")
        self.actionSet_Source_Path = QAction(MainWindow)
        self.actionSet_Source_Path.setObjectName(u"actionSet_Source_Path")
        self.actionSet_UMSBT_Language = QAction(MainWindow)
        self.actionSet_UMSBT_Language.setObjectName(u"actionSet_UMSBT_Language")
        self.actionVisibilithy = QAction(MainWindow)
        self.actionVisibilithy.setObjectName(u"actionVisibilithy")
        self.actionShow_Node_Names = QAction(MainWindow)
        self.actionShow_Node_Names.setObjectName(u"actionShow_Node_Names")
        self.actionShow_Node_Names.setCheckable(True)
        self.actionShow_Node_Names.setChecked(True)
        self.actionShow_Node_Properties = QAction(MainWindow)
        self.actionShow_Node_Properties.setObjectName(u"actionShow_Node_Properties")
        self.actionShow_Node_Properties.setCheckable(True)
        self.actionHigh_Refresh_Rate = QAction(MainWindow)
        self.actionHigh_Refresh_Rate.setObjectName(u"actionHigh_Refresh_Rate")
        self.actionHigh_Refresh_Rate.setCheckable(True)
        self.actionSet_MSBT_override = QAction(MainWindow)
        self.actionSet_MSBT_override.setObjectName(u"actionSet_MSBT_override")
        self.actionCompress_Branch_Cases = QAction(MainWindow)
        self.actionCompress_Branch_Cases.setObjectName(u"actionCompress_Branch_Cases")
        self.actionCompress_Branch_Cases.setCheckable(True)
        self.actionHigh_Refresh_Rate_Mode = QAction(MainWindow)
        self.actionHigh_Refresh_Rate_Mode.setObjectName(u"actionHigh_Refresh_Rate_Mode")
        self.actionHigh_Refresh_Rate_Mode.setCheckable(True)
        self.actionOpen_directory = QAction(MainWindow)
        self.actionOpen_directory.setObjectName(u"actionOpen_directory")
        self.actionOpen_Autosave_Directory = QAction(MainWindow)
        self.actionOpen_Autosave_Directory.setObjectName(u"actionOpen_Autosave_Directory")
        self.actionLoad_last_configuration = QAction(MainWindow)
        self.actionLoad_last_configuration.setObjectName(u"actionLoad_last_configuration")
        self.actionLoad_last_configuration.setEnabled(False)
        self.actionDisable_Hardware_Acceleration = QAction(MainWindow)
        self.actionDisable_Hardware_Acceleration.setObjectName(u"actionDisable_Hardware_Acceleration")
        self.actionDisable_Hardware_Acceleration.setCheckable(True)
        self.actionDisable_Hardware_Acceleration.setChecked(False)
        self.actionOverview_guide = QAction(MainWindow)
        self.actionOverview_guide.setObjectName(u"actionOverview_guide")
        self.actionConfig_guide = QAction(MainWindow)
        self.actionConfig_guide.setObjectName(u"actionConfig_guide")
        self.actionPreviewing_guide = QAction(MainWindow)
        self.actionPreviewing_guide.setObjectName(u"actionPreviewing_guide")
        self.actionAbout = QAction(MainWindow)
        self.actionAbout.setObjectName(u"actionAbout")
        self.actionResetr = QAction(MainWindow)
        self.actionResetr.setObjectName(u"actionResetr")
        self.actionReset_message_data = QAction(MainWindow)
        self.actionReset_message_data.setObjectName(u"actionReset_message_data")
        self.actionReset_message_data.setEnabled(False)
        self.actionUndo = QAction(MainWindow)
        self.actionUndo.setObjectName(u"actionUndo")
        self.actionUndo.setEnabled(False)
        self.actionUndo.setShortcutContext(Qt.ShortcutContext.WindowShortcut)
        self.actionRedo = QAction(MainWindow)
        self.actionRedo.setObjectName(u"actionRedo")
        self.actionRedo.setEnabled(False)
        self.actionLight_mode = QAction(MainWindow)
        self.actionLight_mode.setObjectName(u"actionLight_mode")
        self.actionLight_mode.setCheckable(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setTabPosition(QTabWidget.TabPosition.North)
        self.tab_7 = QWidget()
        self.tab_7.setObjectName(u"tab_7")
        self.gridLayout_2 = QGridLayout(self.tab_7)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.flowchartView = FlowchartView(self.tab_7)
        self.flowchartView.setObjectName(u"flowchartView")

        self.gridLayout_2.addWidget(self.flowchartView, 0, 1, 1, 1)

        self.fileContainer = QWidget(self.tab_7)
        self.fileContainer.setObjectName(u"fileContainer")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.fileContainer.sizePolicy().hasHeightForWidth())
        self.fileContainer.setSizePolicy(sizePolicy)
        self.fileContainer.setMaximumSize(QSize(400, 16777215))

        self.gridLayout_2.addWidget(self.fileContainer, 0, 0, 1, 1)

        self.sideBar = QWidget(self.tab_7)
        self.sideBar.setObjectName(u"sideBar")
        self.sideBar.setMaximumSize(QSize(400, 16777215))
        self.verticalLayout = QVBoxLayout(self.sideBar)
        self.verticalLayout.setSpacing(11)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.widget_11 = QWidget(self.sideBar)
        self.widget_11.setObjectName(u"widget_11")
        self.horizontalLayout = QHBoxLayout(self.widget_11)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.flowchartLabel = Label(self.widget_11)
        self.flowchartLabel.setObjectName(u"flowchartLabel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.flowchartLabel.sizePolicy().hasHeightForWidth())
        self.flowchartLabel.setSizePolicy(sizePolicy1)
        font = QFont()
        font.setPointSize(13)
        self.flowchartLabel.setFont(font)

        self.horizontalLayout.addWidget(self.flowchartLabel)

        self.flowchartCountLabel = Label(self.widget_11)
        self.flowchartCountLabel.setObjectName(u"flowchartCountLabel")
        self.flowchartCountLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.flowchartCountLabel.setMargin(1)

        self.horizontalLayout.addWidget(self.flowchartCountLabel)


        self.verticalLayout.addWidget(self.widget_11)

        self.entryList = EntryList(self.sideBar)
        self.entryList.setObjectName(u"entryList")
        self.entryList.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout.addWidget(self.entryList)

        self.nodeLabel = Label(self.sideBar)
        self.nodeLabel.setObjectName(u"nodeLabel")
        font1 = QFont()
        font1.setPointSize(10)
        self.nodeLabel.setFont(font1)

        self.verticalLayout.addWidget(self.nodeLabel)

        self.dropLabel = Label(self.sideBar)
        self.dropLabel.setObjectName(u"dropLabel")

        self.verticalLayout.addWidget(self.dropLabel)

        self.dragContainer = QWidget(self.sideBar)
        self.dragContainer.setObjectName(u"dragContainer")
        self.dragContainer.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.dragContainer.setStyleSheet(u"QPushButton {\n"
"    color: #ffffff;\n"
"    border-radius: 8px;\n"
"    padding: 4px 8px;\n"
"}\n"
"\n"
"#messageButton {\n"
"    background-color: rgba(175, 92, 30, 0.70);;\n"
"}\n"
"#messageButton:hover {\n"
"    background-color: rgba(175, 92, 30, 0.80);\n"
"}\n"
"\n"
"#branchButton {\n"
"    background-color: rgba(15, 108, 224, 0.70);\n"
"}\n"
"#branchButton:hover {\n"
"    background-color: rgba(15, 108, 224, 0.80);\n"
"}\n"
"\n"
"#eventButton {\n"
"    background-color: rgba(105, 105, 115, 0.40);\n"
"}\n"
"#eventButton:hover {\n"
"    background-color: rgba(105, 105, 115, 0.90);\n"
"}\n"
"\n"
"#entryButton, #jumpButton {\n"
"    color: #000000;\n"
"    background-color: rgba(255, 255, 255, 0.90);\n"
"}\n"
"#entryButton:hover, #jumpButton:hover {\n"
"    background-color: rgba(255, 255, 255, 1);\n"
"}\n"
"")
        self.verticalLayout_3 = QVBoxLayout(self.dragContainer)
        self.verticalLayout_3.setSpacing(9)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.widget_2 = QWidget(self.dragContainer)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setStyleSheet(u"")
        self.horizontalLayout_3 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.messageButton = QPushButton(self.widget_2)
        self.messageButton.setObjectName(u"messageButton")
        self.messageButton.setCursor(QCursor(Qt.CursorShape.OpenHandCursor))

        self.horizontalLayout_3.addWidget(self.messageButton)

        self.branchButton = QPushButton(self.widget_2)
        self.branchButton.setObjectName(u"branchButton")
        self.branchButton.setCursor(QCursor(Qt.CursorShape.OpenHandCursor))

        self.horizontalLayout_3.addWidget(self.branchButton)


        self.verticalLayout_3.addWidget(self.widget_2)

        self.widget = QWidget(self.dragContainer)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_2 = QHBoxLayout(self.widget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.eventButton = QPushButton(self.widget)
        self.eventButton.setObjectName(u"eventButton")
        self.eventButton.setCursor(QCursor(Qt.CursorShape.OpenHandCursor))

        self.horizontalLayout_2.addWidget(self.eventButton)

        self.entryButton = QPushButton(self.widget)
        self.entryButton.setObjectName(u"entryButton")
        self.entryButton.setCursor(QCursor(Qt.CursorShape.OpenHandCursor))

        self.horizontalLayout_2.addWidget(self.entryButton)

        self.jumpButton = QPushButton(self.widget)
        self.jumpButton.setObjectName(u"jumpButton")
        self.jumpButton.setCursor(QCursor(Qt.CursorShape.OpenHandCursor))

        self.horizontalLayout_2.addWidget(self.jumpButton)


        self.verticalLayout_3.addWidget(self.widget)


        self.verticalLayout.addWidget(self.dragContainer)

        self.line = QFrame(self.sideBar)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line)

        self.nodeEditor = NodeEditor(self.sideBar)
        self.nodeEditor.setObjectName(u"nodeEditor")

        self.verticalLayout.addWidget(self.nodeEditor)

        self.nodeContainer = QWidget(self.sideBar)
        self.nodeContainer.setObjectName(u"nodeContainer")
        self.nodeContainer.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout_4 = QVBoxLayout(self.nodeContainer)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout.addWidget(self.nodeContainer)


        self.gridLayout_2.addWidget(self.sideBar, 0, 2, 1, 1)

        self.tabWidget.addTab(self.tab_7, "")
        self.nodeWidget = NodeWidget()
        self.nodeWidget.setObjectName(u"nodeWidget")
        self.verticalLayout_2 = QVBoxLayout(self.nodeWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.tabWidget.addTab(self.nodeWidget, "")
        self.infoTab = QWidget()
        self.infoTab.setObjectName(u"infoTab")
        self.infoTab.setStyleSheet(u"QFrame {\n"
"  border-radius: 2px;\n"
"}")
        self.verticalLayout_5 = QVBoxLayout(self.infoTab)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.groupBox_2 = QGroupBox(self.infoTab)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.formLayout = QFormLayout(self.groupBox_2)
        self.formLayout.setObjectName(u"formLayout")
        self.label = QLabel(self.groupBox_2)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)

        self.widget_9 = QWidget(self.groupBox_2)
        self.widget_9.setObjectName(u"widget_9")
        self.horizontalLayout_10 = QHBoxLayout(self.widget_9)
        self.horizontalLayout_10.setSpacing(6)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.pathEdit = QLineEdit(self.widget_9)
        self.pathEdit.setObjectName(u"pathEdit")
        self.pathEdit.setReadOnly(True)

        self.horizontalLayout_10.addWidget(self.pathEdit)

        self.openPathButton = QPushButton(self.widget_9)
        self.openPathButton.setObjectName(u"openPathButton")
        self.openPathButton.setEnabled(False)

        self.horizontalLayout_10.addWidget(self.openPathButton)


        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.widget_9)

        self.label_3 = QLabel(self.groupBox_2)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.endianEdit = QLineEdit(self.groupBox_2)
        self.endianEdit.setObjectName(u"endianEdit")
        self.endianEdit.setReadOnly(True)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.endianEdit)

        self.label_2 = QLabel(self.groupBox_2)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.versionEdit = QLineEdit(self.groupBox_2)
        self.versionEdit.setObjectName(u"versionEdit")
        self.versionEdit.setReadOnly(True)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.versionEdit)

        self.widget_3 = QWidget(self.groupBox_2)
        self.widget_3.setObjectName(u"widget_3")

        self.formLayout.setWidget(13, QFormLayout.ItemRole.LabelRole, self.widget_3)

        self.label_14 = QLabel(self.groupBox_2)
        self.label_14.setObjectName(u"label_14")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_14)

        self.encodingEdit = QLineEdit(self.groupBox_2)
        self.encodingEdit.setObjectName(u"encodingEdit")
        self.encodingEdit.setReadOnly(True)

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.encodingEdit)

        self.label_15 = QLabel(self.groupBox_2)
        self.label_15.setObjectName(u"label_15")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_15)

        self.sizeEdit = QLineEdit(self.groupBox_2)
        self.sizeEdit.setObjectName(u"sizeEdit")
        self.sizeEdit.setReadOnly(True)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.sizeEdit)


        self.verticalLayout_5.addWidget(self.groupBox_2)

        self.groupBox_3 = QGroupBox(self.infoTab)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.formLayout_3 = QFormLayout(self.groupBox_3)
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.label_7 = QLabel(self.groupBox_3)
        self.label_7.setObjectName(u"label_7")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_7)

        self.label_8 = QLabel(self.groupBox_3)
        self.label_8.setObjectName(u"label_8")

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_8)

        self.widget_8 = QWidget(self.groupBox_3)
        self.widget_8.setObjectName(u"widget_8")
        self.horizontalLayout_4 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.sourcePathEdit = QLineEdit(self.widget_8)
        self.sourcePathEdit.setObjectName(u"sourcePathEdit")
        self.sourcePathEdit.setReadOnly(True)

        self.horizontalLayout_4.addWidget(self.sourcePathEdit)

        self.openSourceButton = QPushButton(self.widget_8)
        self.openSourceButton.setObjectName(u"openSourceButton")
        self.openSourceButton.setEnabled(False)

        self.horizontalLayout_4.addWidget(self.openSourceButton)


        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.FieldRole, self.widget_8)

        self.label_6 = QLabel(self.groupBox_3)
        self.label_6.setObjectName(u"label_6")

        self.formLayout_3.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.overrideEdit = QLineEdit(self.groupBox_3)
        self.overrideEdit.setObjectName(u"overrideEdit")
        self.overrideEdit.setReadOnly(True)

        self.formLayout_3.setWidget(2, QFormLayout.ItemRole.FieldRole, self.overrideEdit)

        self.widget_10 = QWidget(self.groupBox_3)
        self.widget_10.setObjectName(u"widget_10")
        self.horizontalLayout_11 = QHBoxLayout(self.widget_10)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.configEdit = QLineEdit(self.widget_10)
        self.configEdit.setObjectName(u"configEdit")
        self.configEdit.setReadOnly(True)

        self.horizontalLayout_11.addWidget(self.configEdit)

        self.openConfigButton = QPushButton(self.widget_10)
        self.openConfigButton.setObjectName(u"openConfigButton")
        self.openConfigButton.setEnabled(False)

        self.horizontalLayout_11.addWidget(self.openConfigButton)


        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.widget_10)


        self.verticalLayout_5.addWidget(self.groupBox_3)

        self.groupBox = QGroupBox(self.infoTab)
        self.groupBox.setObjectName(u"groupBox")
        self.formLayout_2 = QFormLayout(self.groupBox)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.flowchartCountEdit = QLineEdit(self.groupBox)
        self.flowchartCountEdit.setObjectName(u"flowchartCountEdit")
        self.flowchartCountEdit.setReadOnly(True)

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.flowchartCountEdit)

        self.nodeCountEdit = QLineEdit(self.groupBox)
        self.nodeCountEdit.setObjectName(u"nodeCountEdit")
        self.nodeCountEdit.setReadOnly(True)

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.nodeCountEdit)

        self.widget_7 = QWidget(self.groupBox)
        self.widget_7.setObjectName(u"widget_7")
        self.widget_7.setStyleSheet(u"QFrame#messageFrame  {\n"
"  background-color: #99521d;\n"
"}")
        self.horizontalLayout_8 = QHBoxLayout(self.widget_7)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(-1, 3, -1, -1)
        self.messageFrame = QFrame(self.widget_7)
        self.messageFrame.setObjectName(u"messageFrame")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(10)
        sizePolicy2.setVerticalStretch(10)
        sizePolicy2.setHeightForWidth(self.messageFrame.sizePolicy().hasHeightForWidth())
        self.messageFrame.setSizePolicy(sizePolicy2)
        self.messageFrame.setMinimumSize(QSize(8, 8))
        self.messageFrame.setMaximumSize(QSize(8, 8))
        self.messageFrame.setStyleSheet(u"")
        self.messageFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.messageFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.messageFrame.setLineWidth(-1)

        self.horizontalLayout_8.addWidget(self.messageFrame)

        self.label_12 = QLabel(self.widget_7)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_8.addWidget(self.label_12)


        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.widget_7)

        self.branchEdit = QLineEdit(self.groupBox)
        self.branchEdit.setObjectName(u"branchEdit")
        self.branchEdit.setReadOnly(True)

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.FieldRole, self.branchEdit)

        self.eventEdit = QLineEdit(self.groupBox)
        self.eventEdit.setObjectName(u"eventEdit")
        self.eventEdit.setReadOnly(True)

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.FieldRole, self.eventEdit)

        self.jumpEdit = QLineEdit(self.groupBox)
        self.jumpEdit.setObjectName(u"jumpEdit")
        self.jumpEdit.setReadOnly(True)

        self.formLayout_2.setWidget(5, QFormLayout.ItemRole.FieldRole, self.jumpEdit)

        self.widget_6 = QWidget(self.groupBox)
        self.widget_6.setObjectName(u"widget_6")
        self.widget_6.setStyleSheet(u"QFrame#branchFrame {\n"
"  background-color: #0a62d6;\n"
"}")
        self.horizontalLayout_7 = QHBoxLayout(self.widget_6)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(-1, 3, -1, -1)
        self.branchFrame = QFrame(self.widget_6)
        self.branchFrame.setObjectName(u"branchFrame")
        sizePolicy2.setHeightForWidth(self.branchFrame.sizePolicy().hasHeightForWidth())
        self.branchFrame.setSizePolicy(sizePolicy2)
        self.branchFrame.setMinimumSize(QSize(8, 8))
        self.branchFrame.setMaximumSize(QSize(8, 8))
        self.branchFrame.setStyleSheet(u"")
        self.branchFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.branchFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.branchFrame.setLineWidth(-1)

        self.horizontalLayout_7.addWidget(self.branchFrame)

        self.label_11 = QLabel(self.widget_6)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_7.addWidget(self.label_11)


        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.LabelRole, self.widget_6)

        self.widget_5 = QWidget(self.groupBox)
        self.widget_5.setObjectName(u"widget_5")
        self.widget_5.setStyleSheet(u"QFrame#eventFrame {\n"
"  background-color: #5a5a5a;\n"
"}")
        self.horizontalLayout_6 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(-1, 3, -1, -1)
        self.eventFrame = QFrame(self.widget_5)
        self.eventFrame.setObjectName(u"eventFrame")
        sizePolicy2.setHeightForWidth(self.eventFrame.sizePolicy().hasHeightForWidth())
        self.eventFrame.setSizePolicy(sizePolicy2)
        self.eventFrame.setMinimumSize(QSize(8, 8))
        self.eventFrame.setMaximumSize(QSize(8, 8))
        self.eventFrame.setStyleSheet(u"")
        self.eventFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.eventFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.eventFrame.setLineWidth(-1)

        self.horizontalLayout_6.addWidget(self.eventFrame)

        self.label_10 = QLabel(self.widget_5)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_6.addWidget(self.label_10)


        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.LabelRole, self.widget_5)

        self.widget_4 = QWidget(self.groupBox)
        self.widget_4.setObjectName(u"widget_4")
        self.widget_4.setStyleSheet(u"QFrame#jumpFrame {\n"
"  background-color: #ffffff;\n"
"}")
        self.horizontalLayout_5 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(-1, 3, -1, -1)
        self.jumpFrame = QFrame(self.widget_4)
        self.jumpFrame.setObjectName(u"jumpFrame")
        sizePolicy2.setHeightForWidth(self.jumpFrame.sizePolicy().hasHeightForWidth())
        self.jumpFrame.setSizePolicy(sizePolicy2)
        self.jumpFrame.setMinimumSize(QSize(8, 8))
        self.jumpFrame.setMaximumSize(QSize(8, 8))
        self.jumpFrame.setStyleSheet(u"")
        self.jumpFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.jumpFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.jumpFrame.setLineWidth(-1)

        self.horizontalLayout_5.addWidget(self.jumpFrame)

        self.label_9 = QLabel(self.widget_4)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_5.addWidget(self.label_9)


        self.formLayout_2.setWidget(5, QFormLayout.ItemRole.LabelRole, self.widget_4)

        self.messageEdit = QLineEdit(self.groupBox)
        self.messageEdit.setObjectName(u"messageEdit")
        self.messageEdit.setReadOnly(True)

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.messageEdit)

        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_5)


        self.verticalLayout_5.addWidget(self.groupBox)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer)

        self.tabWidget.addTab(self.infoTab, "")
        self.configWidget = ConfigWidget()
        self.configWidget.setObjectName(u"configWidget")
        self.tabWidget.addTab(self.configWidget, "")

        self.gridLayout.addWidget(self.tabWidget, 2, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1503, 33))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuFlowchart = QMenu(self.menubar)
        self.menuFlowchart.setObjectName(u"menuFlowchart")
        self.menuSettings = QMenu(self.menubar)
        self.menuSettings.setObjectName(u"menuSettings")
        self.menuDisplay = QMenu(self.menuSettings)
        self.menuDisplay.setObjectName(u"menuDisplay")
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        self.menuGuides = QMenu(self.menuHelp)
        self.menuGuides.setObjectName(u"menuGuides")
        self.menuEdit = QMenu(self.menubar)
        self.menuEdit.setObjectName(u"menuEdit")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        self.statusbar.setStyleSheet(u"color: gray;")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuEdit.menuAction())
        self.menubar.addAction(self.menuFlowchart.menuAction())
        self.menubar.addAction(self.menuSettings.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        self.menuFile.addAction(self.actionNew)
        self.menuFile.addAction(self.actionOpen)
        self.menuFile.addAction(self.actionSave)
        self.menuFile.addAction(self.actionSave_as)
        self.menuFile.addAction(self.actionOpen_directory)
        self.menuFile.addAction(self.actionOpen_Autosave_Directory)
        self.menuFile.addAction(self.actionLoad_last_configuration)
        self.menuFlowchart.addAction(self.actionSet_Source_Path)
        self.menuFlowchart.addAction(self.actionSet_MSBT_override)
        self.menuFlowchart.addSeparator()
        self.menuFlowchart.addSeparator()
        self.menuFlowchart.addAction(self.actionReset_message_data)
        self.menuSettings.addAction(self.actionShow_Node_Names)
        self.menuSettings.addAction(self.actionShow_Node_Properties)
        self.menuSettings.addAction(self.actionCompress_Branch_Cases)
        self.menuSettings.addSeparator()
        self.menuSettings.addAction(self.menuDisplay.menuAction())
        self.menuDisplay.addAction(self.actionHigh_Refresh_Rate_Mode)
        self.menuDisplay.addAction(self.actionDisable_Hardware_Acceleration)
        self.menuHelp.addAction(self.menuGuides.menuAction())
        self.menuHelp.addAction(self.actionAbout)
        self.menuGuides.addAction(self.actionOverview_guide)
        self.menuGuides.addAction(self.actionConfig_guide)
        self.menuGuides.addAction(self.actionPreviewing_guide)
        self.menuEdit.addAction(self.actionUndo)
        self.menuEdit.addAction(self.actionRedo)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)
        self.openPathButton.setDefault(True)
        self.openSourceButton.setDefault(True)
        self.openConfigButton.setDefault(True)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionNew.setText(QCoreApplication.translate("MainWindow", u"New", None))
#if QT_CONFIG(shortcut)
        self.actionNew.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+N", None))
#endif // QT_CONFIG(shortcut)
        self.actionOpen.setText(QCoreApplication.translate("MainWindow", u"Open", None))
#if QT_CONFIG(shortcut)
        self.actionOpen.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+O", None))
#endif // QT_CONFIG(shortcut)
        self.actionSave.setText(QCoreApplication.translate("MainWindow", u"Save", None))
#if QT_CONFIG(shortcut)
        self.actionSave.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+S", None))
#endif // QT_CONFIG(shortcut)
        self.actionSave_as.setText(QCoreApplication.translate("MainWindow", u"Save as", None))
#if QT_CONFIG(shortcut)
        self.actionSave_as.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+S", None))
#endif // QT_CONFIG(shortcut)
        self.actionSet_Source_Path.setText(QCoreApplication.translate("MainWindow", u"Set source path", None))
        self.actionSet_UMSBT_Language.setText(QCoreApplication.translate("MainWindow", u"Set UMSBT language", None))
        self.actionVisibilithy.setText(QCoreApplication.translate("MainWindow", u"Show Node Properties", None))
        self.actionShow_Node_Names.setText(QCoreApplication.translate("MainWindow", u"Show node names", None))
        self.actionShow_Node_Properties.setText(QCoreApplication.translate("MainWindow", u"Show node properties", None))
        self.actionHigh_Refresh_Rate.setText(QCoreApplication.translate("MainWindow", u"High Refresh Rate Mode", None))
        self.actionSet_MSBT_override.setText(QCoreApplication.translate("MainWindow", u"Set MSBT override", None))
        self.actionCompress_Branch_Cases.setText(QCoreApplication.translate("MainWindow", u"Compress branch cases", None))
        self.actionHigh_Refresh_Rate_Mode.setText(QCoreApplication.translate("MainWindow", u"High refresh rate mode", None))
        self.actionOpen_directory.setText(QCoreApplication.translate("MainWindow", u"Open directory", None))
#if QT_CONFIG(shortcut)
        self.actionOpen_directory.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+O", None))
#endif // QT_CONFIG(shortcut)
        self.actionOpen_Autosave_Directory.setText(QCoreApplication.translate("MainWindow", u"Open autosave directory", None))
#if QT_CONFIG(shortcut)
        self.actionOpen_Autosave_Directory.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+A", None))
#endif // QT_CONFIG(shortcut)
        self.actionLoad_last_configuration.setText(QCoreApplication.translate("MainWindow", u"Load last config and source path", None))
#if QT_CONFIG(shortcut)
        self.actionLoad_last_configuration.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+L", None))
#endif // QT_CONFIG(shortcut)
        self.actionDisable_Hardware_Acceleration.setText(QCoreApplication.translate("MainWindow", u"Disable hardware acceleration", None))
        self.actionOverview_guide.setText(QCoreApplication.translate("MainWindow", u"Overview + usage guide", None))
        self.actionConfig_guide.setText(QCoreApplication.translate("MainWindow", u"Config guide", None))
        self.actionPreviewing_guide.setText(QCoreApplication.translate("MainWindow", u"Previewing MSBT/MSBF guide", None))
        self.actionAbout.setText(QCoreApplication.translate("MainWindow", u"About", None))
        self.actionResetr.setText(QCoreApplication.translate("MainWindow", u"Resetr", None))
        self.actionReset_message_data.setText(QCoreApplication.translate("MainWindow", u"Reset message data", None))
        self.actionUndo.setText(QCoreApplication.translate("MainWindow", u"Undo", None))
#if QT_CONFIG(shortcut)
        self.actionUndo.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Z", None))
#endif // QT_CONFIG(shortcut)
        self.actionRedo.setText(QCoreApplication.translate("MainWindow", u"Redo", None))
#if QT_CONFIG(shortcut)
        self.actionRedo.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+Z", None))
#endif // QT_CONFIG(shortcut)
        self.actionLight_mode.setText(QCoreApplication.translate("MainWindow", u"Light mode", None))
        self.flowchartLabel.setText(QCoreApplication.translate("MainWindow", u"Flowcharts", None))
        self.flowchartCountLabel.setText("")
        self.nodeLabel.setText(QCoreApplication.translate("MainWindow", u"Drag & Drop", None))
        self.dropLabel.setText(QCoreApplication.translate("MainWindow", u"Drop onto an existing node to add it as a child", None))
        self.messageButton.setText(QCoreApplication.translate("MainWindow", u"MESSAGE", None))
        self.branchButton.setText(QCoreApplication.translate("MainWindow", u"BRANCH", None))
        self.eventButton.setText(QCoreApplication.translate("MainWindow", u"EVENT", None))
        self.entryButton.setText(QCoreApplication.translate("MainWindow", u"ENTRY", None))
        self.jumpButton.setText(QCoreApplication.translate("MainWindow", u"JUMP", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_7), QCoreApplication.translate("MainWindow", u"MSBF", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.nodeWidget), QCoreApplication.translate("MainWindow", u"Nodes", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"File Info", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Path", None))
        self.pathEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"No path set", None))
        self.openPathButton.setText(QCoreApplication.translate("MainWindow", u"> Open", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Endian", None))
        self.endianEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Version", None))
        self.versionEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Encoding", None))
        self.encodingEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Size", None))
        self.sizeEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"Active Data", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Current Config", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Source Path", None))
        self.sourcePathEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"No source path set", None))
        self.openSourceButton.setText(QCoreApplication.translate("MainWindow", u" > Open", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"MSBT Override", None))
        self.overrideEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"No MSBT override set", None))
        self.configEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"No config loaded", None))
        self.openConfigButton.setText(QCoreApplication.translate("MainWindow", u"> Open", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Flowchart Stats", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Flowchart Count", None))
        self.flowchartCountEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.nodeCountEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Message Nodes", None))
        self.branchEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.eventEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.jumpEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Branch Nodes", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Event Nodes", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Jump Nodes", None))
        self.messageEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Total Nodes", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.infoTab), QCoreApplication.translate("MainWindow", u"Info", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.configWidget), QCoreApplication.translate("MainWindow", u"Config", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuFlowchart.setTitle(QCoreApplication.translate("MainWindow", u"Message", None))
        self.menuSettings.setTitle(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.menuDisplay.setTitle(QCoreApplication.translate("MainWindow", u"Display", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
        self.menuGuides.setTitle(QCoreApplication.translate("MainWindow", u"Documentation", None))
        self.menuEdit.setTitle(QCoreApplication.translate("MainWindow", u"Edit", None))
    # retranslateUi

