# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'node_widget.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QGridLayout,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

from PySide6Qlementine import (Label, SegmentedControl)
from msbf_editor.node_table import NodeTable

class Ui_NodeWidget(object):
    def setupUi(self, NodeWidget):
        if not NodeWidget.objectName():
            NodeWidget.setObjectName(u"NodeWidget")
        NodeWidget.resize(981, 463)
        self.verticalLayout = QVBoxLayout(NodeWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.widget_2 = QWidget(NodeWidget)
        self.widget_2.setObjectName(u"widget_2")
        self.horizontalLayout_2 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer = QSpacerItem(960, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.countLabel = Label(self.widget_2)
        self.countLabel.setObjectName(u"countLabel")
        font = QFont()
        font.setPointSize(11)
        self.countLabel.setFont(font)
        self.countLabel.setStyleSheet(u"")
        self.countLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.countLabel)


        self.verticalLayout.addWidget(self.widget_2)

        self.nodeTable = NodeTable(NodeWidget)
        self.nodeTable.setObjectName(u"nodeTable")
        self.nodeTable.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.nodeTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.verticalLayout.addWidget(self.nodeTable)

        self.addNodeButton = QPushButton(NodeWidget)
        self.addNodeButton.setObjectName(u"addNodeButton")

        self.verticalLayout.addWidget(self.addNodeButton)

        self.groupBox = QGroupBox(NodeWidget)
        self.groupBox.setObjectName(u"groupBox")
        self.gridLayout_3 = QGridLayout(self.groupBox)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout_3.addWidget(self.label, 3, 0, 1, 1)

        self.gotoIDEdit = QLineEdit(self.groupBox)
        self.gotoIDEdit.setObjectName(u"gotoIDEdit")

        self.gridLayout_3.addWidget(self.gotoIDEdit, 1, 3, 1, 1)

        self.showTypeControl = SegmentedControl(self.groupBox)
        self.showTypeControl.setObjectName(u"showTypeControl")

        self.gridLayout_3.addWidget(self.showTypeControl, 2, 3, 1, 1)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout_3.addWidget(self.label_2, 2, 0, 1, 1)

        self.definitionCombo = QComboBox(self.groupBox)
        self.definitionCombo.setObjectName(u"definitionCombo")
        self.definitionCombo.setEnabled(False)

        self.gridLayout_3.addWidget(self.definitionCombo, 3, 3, 1, 1)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout_3.addWidget(self.label_4, 1, 0, 1, 1)


        self.verticalLayout.addWidget(self.groupBox)


        self.retranslateUi(NodeWidget)

        self.addNodeButton.setDefault(False)


        QMetaObject.connectSlotsByName(NodeWidget)
    # setupUi

    def retranslateUi(self, NodeWidget):
        NodeWidget.setWindowTitle(QCoreApplication.translate("NodeWidget", u"Form", None))
        self.countLabel.setText(QCoreApplication.translate("NodeWidget", u"Node count:", None))
        self.addNodeButton.setText(QCoreApplication.translate("NodeWidget", u"Add Node", None))
        self.groupBox.setTitle(QCoreApplication.translate("NodeWidget", u"Search", None))
        self.label.setText(QCoreApplication.translate("NodeWidget", u"Show only nodes of this definition:", None))
        self.label_2.setText(QCoreApplication.translate("NodeWidget", u"Show only nodes of type:", None))
        self.label_4.setText(QCoreApplication.translate("NodeWidget", u"Go to Node ID:", None))
    # retranslateUi

