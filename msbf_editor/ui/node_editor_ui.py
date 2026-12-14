# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'node_editor.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

from PySide6Qlementine import Label
from msbf_editor.node_stack import NodeStack

class Ui_NodeEditor(object):
    def setupUi(self, NodeEditor):
        if not NodeEditor.objectName():
            NodeEditor.setObjectName(u"NodeEditor")
        NodeEditor.resize(564, 464)
        self.verticalLayout = QVBoxLayout(NodeEditor)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.labelContainer = QWidget(NodeEditor)
        self.labelContainer.setObjectName(u"labelContainer")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelContainer.sizePolicy().hasHeightForWidth())
        self.labelContainer.setSizePolicy(sizePolicy)
        self.horizontalLayout_3 = QHBoxLayout(self.labelContainer)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.nodeFrame = QFrame(self.labelContainer)
        self.nodeFrame.setObjectName(u"nodeFrame")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(10)
        sizePolicy1.setVerticalStretch(10)
        sizePolicy1.setHeightForWidth(self.nodeFrame.sizePolicy().hasHeightForWidth())
        self.nodeFrame.setSizePolicy(sizePolicy1)
        self.nodeFrame.setMaximumSize(QSize(8, 8))
        self.nodeFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.nodeFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.nodeFrame.setLineWidth(-1)

        self.horizontalLayout_3.addWidget(self.nodeFrame)

        self.nodeLabel = Label(self.labelContainer)
        self.nodeLabel.setObjectName(u"nodeLabel")
        sizePolicy.setHeightForWidth(self.nodeLabel.sizePolicy().hasHeightForWidth())
        self.nodeLabel.setSizePolicy(sizePolicy)
        font = QFont()
        font.setPointSize(12)
        font.setWeight(QFont.DemiBold)
        self.nodeLabel.setFont(font)
        self.nodeLabel.setMargin(0)

        self.horizontalLayout_3.addWidget(self.nodeLabel)


        self.verticalLayout.addWidget(self.labelContainer)

        self.nodeStack = NodeStack(NodeEditor)
        self.nodeStack.setObjectName(u"nodeStack")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.nodeStack.sizePolicy().hasHeightForWidth())
        self.nodeStack.setSizePolicy(sizePolicy2)
        self.nodeStack.setStyleSheet(u"")

        self.verticalLayout.addWidget(self.nodeStack)

        self.applyContainer = QWidget(NodeEditor)
        self.applyContainer.setObjectName(u"applyContainer")
        self.horizontalLayout = QHBoxLayout(self.applyContainer)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.applyButton = QPushButton(self.applyContainer)
        self.applyButton.setObjectName(u"applyButton")
        self.applyButton.setAutoDefault(True)

        self.horizontalLayout.addWidget(self.applyButton)

        self.cancelButton = QPushButton(self.applyContainer)
        self.cancelButton.setObjectName(u"cancelButton")

        self.horizontalLayout.addWidget(self.cancelButton)


        self.verticalLayout.addWidget(self.applyContainer)


        self.retranslateUi(NodeEditor)

        self.nodeStack.setCurrentIndex(-1)
        self.applyButton.setDefault(True)


        QMetaObject.connectSlotsByName(NodeEditor)
    # setupUi

    def retranslateUi(self, NodeEditor):
        NodeEditor.setWindowTitle(QCoreApplication.translate("NodeEditor", u"Form", None))
        self.nodeLabel.setText(QCoreApplication.translate("NodeEditor", u"Node X", None))
        self.applyButton.setText(QCoreApplication.translate("NodeEditor", u"Apply", None))
        self.cancelButton.setText(QCoreApplication.translate("NodeEditor", u"Cancel", None))
    # retranslateUi

