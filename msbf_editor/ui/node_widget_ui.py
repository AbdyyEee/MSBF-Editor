# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'node_widget.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import QCoreApplication, QMetaObject, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from PySide6Qlementine import Label, SegmentedControl

from msbf_editor.node_table import NodeTable


class Ui_NodeWidget(object):
    def setupUi(self, NodeWidget):
        if not NodeWidget.objectName():
            NodeWidget.setObjectName(u"NodeWidget")
        NodeWidget.resize(981, 463)
        self.verticalLayout = QVBoxLayout(NodeWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.countLabel = Label(NodeWidget)
        self.countLabel.setObjectName(u"countLabel")
        font = QFont()
        font.setPointSize(11)
        self.countLabel.setFont(font)
        self.countLabel.setStyleSheet(u"")
        self.countLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout.addWidget(self.countLabel)

        self.nodeTable = NodeTable(NodeWidget)
        self.nodeTable.setObjectName(u"nodeTable")
        self.nodeTable.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.nodeTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.verticalLayout.addWidget(self.nodeTable)

        self.widget = QWidget(NodeWidget)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout = QHBoxLayout(self.widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(6, 6, 6, 6)
        self.label_4 = QLabel(self.widget)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout.addWidget(self.label_4)

        self.gotoIDEdit = QLineEdit(self.widget)
        self.gotoIDEdit.setObjectName(u"gotoIDEdit")

        self.horizontalLayout.addWidget(self.gotoIDEdit)

        self.addNodeButton = QPushButton(self.widget)
        self.addNodeButton.setObjectName(u"addNodeButton")

        self.horizontalLayout.addWidget(self.addNodeButton)


        self.verticalLayout.addWidget(self.widget)

        self.groupBox = QGroupBox(NodeWidget)
        self.groupBox.setObjectName(u"groupBox")
        self.gridLayout_3 = QGridLayout(self.groupBox)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout_3.addWidget(self.label, 2, 0, 1, 1)

        self.showTypeControl = SegmentedControl(self.groupBox)
        self.showTypeControl.setObjectName(u"showTypeControl")

        self.gridLayout_3.addWidget(self.showTypeControl, 1, 3, 1, 1)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout_3.addWidget(self.label_2, 1, 0, 1, 1)

        self.definitionCombo = QComboBox(self.groupBox)
        self.definitionCombo.setObjectName(u"definitionCombo")
        self.definitionCombo.setEnabled(False)

        self.gridLayout_3.addWidget(self.definitionCombo, 2, 3, 1, 1)


        self.verticalLayout.addWidget(self.groupBox)


        self.retranslateUi(NodeWidget)

        self.addNodeButton.setDefault(True)


        QMetaObject.connectSlotsByName(NodeWidget)
    # setupUi

    def retranslateUi(self, NodeWidget):
        NodeWidget.setWindowTitle(QCoreApplication.translate("NodeWidget", u"Form", None))
        self.countLabel.setText(QCoreApplication.translate("NodeWidget", u"Node count:", None))
        self.label_4.setText(QCoreApplication.translate("NodeWidget", u"Go to Node ID", None))
        self.addNodeButton.setText(QCoreApplication.translate("NodeWidget", u"Add Node", None))
        self.groupBox.setTitle(QCoreApplication.translate("NodeWidget", u"Search", None))
        self.label.setText(QCoreApplication.translate("NodeWidget", u"Show only nodes of this definition:", None))
        self.label_2.setText(QCoreApplication.translate("NodeWidget", u"Show only nodes of type:", None))
    # retranslateUi

