# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QTabWidget, QVBoxLayout,
    QWidget)

from PySide6Qlementine import Label
from msbf_editor.config_widget import ConfigWidget
from msbf_editor.entry_list import EntryList
from msbf_editor.flowchart_view import FlowchartView
from msbf_editor.node_editor import NodeEditor
from msbf_editor.node_widgets import NodeWidget
from . import icons_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1416, 895)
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
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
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
        self.flowchartLabel = Label(self.sideBar)
        self.flowchartLabel.setObjectName(u"flowchartLabel")
        font = QFont()
        font.setPointSize(13)
        self.flowchartLabel.setFont(font)

        self.verticalLayout.addWidget(self.flowchartLabel)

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
        self.configWidget = ConfigWidget()
        self.configWidget.setObjectName(u"configWidget")
        self.horizontalLayout = QHBoxLayout(self.configWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.tabWidget.addTab(self.configWidget, "")

        self.gridLayout.addWidget(self.tabWidget, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1416, 33))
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
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        self.statusbar.setStyleSheet(u"color: gray;")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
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
        self.menuSettings.addAction(self.actionShow_Node_Names)
        self.menuSettings.addAction(self.actionShow_Node_Properties)
        self.menuSettings.addAction(self.actionCompress_Branch_Cases)
        self.menuSettings.addAction(self.menuDisplay.menuAction())
        self.menuDisplay.addAction(self.actionHigh_Refresh_Rate_Mode)
        self.menuDisplay.addAction(self.actionDisable_Hardware_Acceleration)
        self.menuHelp.addAction(self.menuGuides.menuAction())
        self.menuHelp.addAction(self.actionAbout)
        self.menuGuides.addAction(self.actionOverview_guide)
        self.menuGuides.addAction(self.actionConfig_guide)
        self.menuGuides.addAction(self.actionPreviewing_guide)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(2)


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
        self.flowchartLabel.setText(QCoreApplication.translate("MainWindow", u"Flowcharts", None))
        self.nodeLabel.setText(QCoreApplication.translate("MainWindow", u"Drag & Drop", None))
        self.messageButton.setText(QCoreApplication.translate("MainWindow", u"MESSAGE", None))
        self.branchButton.setText(QCoreApplication.translate("MainWindow", u"BRANCH", None))
        self.eventButton.setText(QCoreApplication.translate("MainWindow", u"EVENT", None))
        self.entryButton.setText(QCoreApplication.translate("MainWindow", u"ENTRY", None))
        self.jumpButton.setText(QCoreApplication.translate("MainWindow", u"JUMP", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_7), QCoreApplication.translate("MainWindow", u"MSBF", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.nodeWidget), QCoreApplication.translate("MainWindow", u"Nodes", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.configWidget), QCoreApplication.translate("MainWindow", u"Config", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuFlowchart.setTitle(QCoreApplication.translate("MainWindow", u"Message", None))
        self.menuSettings.setTitle(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.menuDisplay.setTitle(QCoreApplication.translate("MainWindow", u"Display", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
        self.menuGuides.setTitle(QCoreApplication.translate("MainWindow", u"Documentation", None))
    # retranslateUi

