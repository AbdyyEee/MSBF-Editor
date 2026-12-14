# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'node_stack.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QFormLayout,
    QGridLayout, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QSizePolicy, QSpacerItem, QStackedWidget,
    QTextEdit, QVBoxLayout, QWidget)

from PySide6Qlementine import (Label, Switch)
from msbf_editor.case_table import CaseTable
from msbf_editor.parameter_table import ParameterTable

class Ui_NodeStack(object):
    def setupUi(self, NodeStack):
        if not NodeStack.objectName():
            NodeStack.setObjectName(u"NodeStack")
        NodeStack.resize(577, 367)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(NodeStack.sizePolicy().hasHeightForWidth())
        NodeStack.setSizePolicy(sizePolicy)
        font = QFont()
        font.setFamilies([u"Inter 24pt"])
        NodeStack.setFont(font)
        NodeStack.setStyleSheet(u"")
        self.messagePage = QWidget()
        self.messagePage.setObjectName(u"messagePage")
        sizePolicy.setHeightForWidth(self.messagePage.sizePolicy().hasHeightForWidth())
        self.messagePage.setSizePolicy(sizePolicy)
        self.verticalLayout = QVBoxLayout(self.messagePage)
        self.verticalLayout.setSpacing(9)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.messageFileContainer = QWidget(self.messagePage)
        self.messageFileContainer.setObjectName(u"messageFileContainer")
        sizePolicy.setHeightForWidth(self.messageFileContainer.sizePolicy().hasHeightForWidth())
        self.messageFileContainer.setSizePolicy(sizePolicy)
        self.gridLayout_3 = QGridLayout(self.messageFileContainer)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setVerticalSpacing(6)
        self.gridLayout_3.setContentsMargins(0, 0, 0, 0)
        self.msbtCombo = QComboBox(self.messageFileContainer)
        self.msbtCombo.setObjectName(u"msbtCombo")

        self.gridLayout_3.addWidget(self.msbtCombo, 0, 1, 1, 1)

        self.label_4 = QLabel(self.messageFileContainer)
        self.label_4.setObjectName(u"label_4")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_4.sizePolicy().hasHeightForWidth())
        self.label_4.setSizePolicy(sizePolicy1)

        self.gridLayout_3.addWidget(self.label_4, 0, 0, 1, 1)

        self.label_9 = QLabel(self.messageFileContainer)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout_3.addWidget(self.label_9, 1, 0, 1, 1)

        self.labelCombo = QComboBox(self.messageFileContainer)
        self.labelCombo.setObjectName(u"labelCombo")

        self.gridLayout_3.addWidget(self.labelCombo, 1, 1, 1, 1)


        self.verticalLayout.addWidget(self.messageFileContainer)

        self.messageIndexContainer = QWidget(self.messagePage)
        self.messageIndexContainer.setObjectName(u"messageIndexContainer")
        sizePolicy.setHeightForWidth(self.messageIndexContainer.sizePolicy().hasHeightForWidth())
        self.messageIndexContainer.setSizePolicy(sizePolicy)
        self.gridLayout_4 = QGridLayout(self.messageIndexContainer)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.gridLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_10 = QLabel(self.messageIndexContainer)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout_4.addWidget(self.label_10, 0, 0, 1, 1)

        self.msbtIndexEdit = QLineEdit(self.messageIndexContainer)
        self.msbtIndexEdit.setObjectName(u"msbtIndexEdit")
        self.msbtIndexEdit.setReadOnly(False)

        self.gridLayout_4.addWidget(self.msbtIndexEdit, 0, 1, 1, 1)

        self.label_11 = QLabel(self.messageIndexContainer)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout_4.addWidget(self.label_11, 1, 0, 1, 1)

        self.labelIndexEdit = QLineEdit(self.messageIndexContainer)
        self.labelIndexEdit.setObjectName(u"labelIndexEdit")
        self.labelIndexEdit.setReadOnly(False)

        self.gridLayout_4.addWidget(self.labelIndexEdit, 1, 1, 1, 1)


        self.verticalLayout.addWidget(self.messageIndexContainer)

        self.messageViewer = QTextEdit(self.messagePage)
        self.messageViewer.setObjectName(u"messageViewer")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.messageViewer.sizePolicy().hasHeightForWidth())
        self.messageViewer.setSizePolicy(sizePolicy2)
        self.messageViewer.setMinimumSize(QSize(0, 100))
        self.messageViewer.setMaximumSize(QSize(16777215, 16777215))
        font1 = QFont()
        font1.setFamilies([u"Inter 24pt"])
        font1.setPointSize(11)
        font1.setBold(False)
        self.messageViewer.setFont(font1)
        self.messageViewer.setStyleSheet(u"QTextEdit {\n"
"    background-color: palette(base);\n"
"    color: palette(text);\n"
"    border: none;\n"
"    border-left: 3px solid #99521d;\n"
"  }")
        self.messageViewer.setReadOnly(True)

        self.verticalLayout.addWidget(self.messageViewer)

        self.widget_15 = QWidget(self.messagePage)
        self.widget_15.setObjectName(u"widget_15")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.widget_15.sizePolicy().hasHeightForWidth())
        self.widget_15.setSizePolicy(sizePolicy3)
        self.widget_15.setFont(font1)
        self.gridLayout_2 = QGridLayout(self.widget_15)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout.addWidget(self.widget_15)

        NodeStack.addWidget(self.messagePage)
        self.branchPage = QWidget()
        self.branchPage.setObjectName(u"branchPage")
        self.branchPage.setStyleSheet(u"")
        self.verticalLayout_2 = QVBoxLayout(self.branchPage)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.widget_16 = QWidget(self.branchPage)
        self.widget_16.setObjectName(u"widget_16")
        self.gridLayout = QGridLayout(self.widget_16)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setVerticalSpacing(0)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.conditionIDEdit = QLineEdit(self.widget_16)
        self.conditionIDEdit.setObjectName(u"conditionIDEdit")
        font2 = QFont()
        font2.setFamilies([u"Inter 24pt"])
        font2.setPointSize(9)
        self.conditionIDEdit.setFont(font2)

        self.gridLayout.addWidget(self.conditionIDEdit, 0, 1, 1, 1)

        self.label_2 = QLabel(self.widget_16)
        self.label_2.setObjectName(u"label_2")
        font3 = QFont()
        font3.setFamilies([u"Inter 24pt"])
        font3.setPointSize(10)
        font3.setBold(False)
        self.label_2.setFont(font3)

        self.gridLayout.addWidget(self.label_2, 0, 0, 1, 1)

        self.branchDefinitionCombo = QComboBox(self.widget_16)
        self.branchDefinitionCombo.setObjectName(u"branchDefinitionCombo")
        self.branchDefinitionCombo.setFont(font2)
        self.branchDefinitionCombo.setEditable(False)

        self.gridLayout.addWidget(self.branchDefinitionCombo, 1, 1, 1, 1)

        self.label = QLabel(self.widget_16)
        self.label.setObjectName(u"label")
        font4 = QFont()
        font4.setFamilies([u"Inter 24pt"])
        font4.setPointSize(10)
        self.label.setFont(font4)

        self.gridLayout.addWidget(self.label, 1, 0, 1, 1)


        self.verticalLayout_2.addWidget(self.widget_16)

        self.label_3 = QLabel(self.branchPage)
        self.label_3.setObjectName(u"label_3")
        font5 = QFont()
        font5.setFamilies([u"Inter 24pt"])
        font5.setPointSize(11)
        self.label_3.setFont(font5)

        self.verticalLayout_2.addWidget(self.label_3)

        self.caseTable = CaseTable(self.branchPage)
        self.caseTable.setObjectName(u"caseTable")
        self.caseTable.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.caseTable.setStyleSheet(u"QTableView {\n"
"   border: none;\n"
"   border-left: 3px solid #0a62d6;\n"
"}")
        self.caseTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.caseTable.horizontalHeader().setStretchLastSection(True)

        self.verticalLayout_2.addWidget(self.caseTable)

        self.caseInfoLabel = Label(self.branchPage)
        self.caseInfoLabel.setObjectName(u"caseInfoLabel")
        self.caseInfoLabel.setStyleSheet(u"")

        self.verticalLayout_2.addWidget(self.caseInfoLabel)

        self.label_12 = QLabel(self.branchPage)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setFont(font5)
        self.label_12.setStyleSheet(u"")

        self.verticalLayout_2.addWidget(self.label_12)

        self.widget = QWidget(self.branchPage)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout = QHBoxLayout(self.widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_14 = QLabel(self.widget)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setFont(font4)

        self.horizontalLayout.addWidget(self.label_14)

        self.branchPTCombo = QComboBox(self.widget)
        self.branchPTCombo.setObjectName(u"branchPTCombo")

        self.horizontalLayout.addWidget(self.branchPTCombo)


        self.verticalLayout_2.addWidget(self.widget)

        self.branchParameterTable = ParameterTable(self.branchPage)
        self.branchParameterTable.setObjectName(u"branchParameterTable")
        self.branchParameterTable.setStyleSheet(u"QTableView {\n"
"   border: none;\n"
"   border-left: 3px solid #0a62d6;\n"
"}")
        self.branchParameterTable.horizontalHeader().setStretchLastSection(True)

        self.verticalLayout_2.addWidget(self.branchParameterTable)

        NodeStack.addWidget(self.branchPage)
        self.eventPage = QWidget()
        self.eventPage.setObjectName(u"eventPage")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.eventPage.sizePolicy().hasHeightForWidth())
        self.eventPage.setSizePolicy(sizePolicy4)
        font6 = QFont()
        font6.setFamilies([u"Inter 24pt"])
        font6.setPointSize(8)
        self.eventPage.setFont(font6)
        self.verticalLayout_3 = QVBoxLayout(self.eventPage)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.eventContainer = QWidget(self.eventPage)
        self.eventContainer.setObjectName(u"eventContainer")
        sizePolicy.setHeightForWidth(self.eventContainer.sizePolicy().hasHeightForWidth())
        self.eventContainer.setSizePolicy(sizePolicy)
        self.gridLayout_5 = QGridLayout(self.eventContainer)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.gridLayout_5.setHorizontalSpacing(0)
        self.gridLayout_5.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.eventContainer)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font2)

        self.gridLayout_5.addWidget(self.label_5, 0, 0, 1, 1)

        self.eventDefinitionCombo = QComboBox(self.eventContainer)
        self.eventDefinitionCombo.setObjectName(u"eventDefinitionCombo")
        self.eventDefinitionCombo.setFont(font2)
        self.eventDefinitionCombo.setEditable(False)

        self.gridLayout_5.addWidget(self.eventDefinitionCombo, 1, 1, 1, 1)

        self.label_7 = QLabel(self.eventContainer)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font2)

        self.gridLayout_5.addWidget(self.label_7, 1, 0, 1, 1)

        self.eventIDEdit = QLineEdit(self.eventContainer)
        self.eventIDEdit.setObjectName(u"eventIDEdit")
        self.eventIDEdit.setFont(font2)

        self.gridLayout_5.addWidget(self.eventIDEdit, 0, 1, 1, 1)


        self.verticalLayout_3.addWidget(self.eventContainer)

        self.label_6 = QLabel(self.eventPage)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font5)

        self.verticalLayout_3.addWidget(self.label_6)

        self.widget_2 = QWidget(self.eventPage)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setFont(font2)
        self.horizontalLayout_2 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_15 = QLabel(self.widget_2)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_2.addWidget(self.label_15)

        self.eventPTCombo = QComboBox(self.widget_2)
        self.eventPTCombo.setObjectName(u"eventPTCombo")

        self.horizontalLayout_2.addWidget(self.eventPTCombo)


        self.verticalLayout_3.addWidget(self.widget_2)

        self.eventParameterTable = ParameterTable(self.eventPage)
        self.eventParameterTable.setObjectName(u"eventParameterTable")
        self.eventParameterTable.setFont(font2)
        self.eventParameterTable.setStyleSheet(u"QTableView {\n"
"   border: none;\n"
"   border-left: 3px solid #5a5a5a;\n"
"}")

        self.verticalLayout_3.addWidget(self.eventParameterTable)

        NodeStack.addWidget(self.eventPage)
        self.jumpPage = QWidget()
        self.jumpPage.setObjectName(u"jumpPage")
        self.verticalLayout_5 = QVBoxLayout(self.jumpPage)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.jumpFileContainer = QWidget(self.jumpPage)
        self.jumpFileContainer.setObjectName(u"jumpFileContainer")
        self.horizontalLayout_3 = QHBoxLayout(self.jumpFileContainer)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.label_8 = QLabel(self.jumpFileContainer)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_3.addWidget(self.label_8)

        self.msbfCombo = QComboBox(self.jumpFileContainer)
        self.msbfCombo.setObjectName(u"msbfCombo")

        self.horizontalLayout_3.addWidget(self.msbfCombo)


        self.verticalLayout_5.addWidget(self.jumpFileContainer)

        self.jumpIndexContainer = QWidget(self.jumpPage)
        self.jumpIndexContainer.setObjectName(u"jumpIndexContainer")
        self.formLayout = QFormLayout(self.jumpIndexContainer)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label_16 = QLabel(self.jumpIndexContainer)
        self.label_16.setObjectName(u"label_16")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_16)

        self.msbfIndexEdit = QLineEdit(self.jumpIndexContainer)
        self.msbfIndexEdit.setObjectName(u"msbfIndexEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.msbfIndexEdit)

        self.label_19 = QLabel(self.jumpIndexContainer)
        self.label_19.setObjectName(u"label_19")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_19)

        self.nextNodeIDEdit = QLineEdit(self.jumpIndexContainer)
        self.nextNodeIDEdit.setObjectName(u"nextNodeIDEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.nextNodeIDEdit)


        self.verticalLayout_5.addWidget(self.jumpIndexContainer)

        self.widget_3 = QWidget(self.jumpPage)
        self.widget_3.setObjectName(u"widget_3")
        self.verticalLayout_6 = QVBoxLayout(self.widget_3)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.widget_4 = QWidget(self.widget_3)
        self.widget_4.setObjectName(u"widget_4")
        self.horizontalLayout_6 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.label_17 = QLabel(self.widget_4)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_6.addWidget(self.label_17)

        self.targetCombo = QComboBox(self.widget_4)
        self.targetCombo.setObjectName(u"targetCombo")

        self.horizontalLayout_6.addWidget(self.targetCombo)


        self.verticalLayout_6.addWidget(self.widget_4)

        self.msbfIndexSwitch = Switch(self.widget_3)
        self.msbfIndexSwitch.setObjectName(u"msbfIndexSwitch")

        self.verticalLayout_6.addWidget(self.msbfIndexSwitch)


        self.verticalLayout_5.addWidget(self.widget_3)

        self.msbfIndexLabel = Label(self.jumpPage)
        self.msbfIndexLabel.setObjectName(u"msbfIndexLabel")
        font7 = QFont()
        font7.setFamilies([u"Segoe UI"])
        font7.setPointSize(9)
        self.msbfIndexLabel.setFont(font7)
        self.msbfIndexLabel.setStyleSheet(u"")
        self.msbfIndexLabel.setWordWrap(True)

        self.verticalLayout_5.addWidget(self.msbfIndexLabel)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer)

        NodeStack.addWidget(self.jumpPage)
        self.defaultPage = QWidget()
        self.defaultPage.setObjectName(u"defaultPage")
        self.verticalLayout_4 = QVBoxLayout(self.defaultPage)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.nodeContextPlaceholderLabel = QLabel(self.defaultPage)
        self.nodeContextPlaceholderLabel.setObjectName(u"nodeContextPlaceholderLabel")
        font8 = QFont()
        font8.setFamilies([u"Inter 24pt"])
        font8.setPointSize(12)
        font8.setBold(False)
        self.nodeContextPlaceholderLabel.setFont(font8)
        self.nodeContextPlaceholderLabel.setStyleSheet(u"color: gray;")
        self.nodeContextPlaceholderLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.nodeContextPlaceholderLabel)

        NodeStack.addWidget(self.defaultPage)

        self.retranslateUi(NodeStack)

        NodeStack.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(NodeStack)
    # setupUi

    def retranslateUi(self, NodeStack):
        NodeStack.setWindowTitle(QCoreApplication.translate("NodeStack", u"StackedWidget", None))
        self.label_4.setText(QCoreApplication.translate("NodeStack", u"MSBT", None))
        self.label_9.setText(QCoreApplication.translate("NodeStack", u"Label", None))
        self.label_10.setText(QCoreApplication.translate("NodeStack", u"MSBT Index", None))
        self.label_11.setText(QCoreApplication.translate("NodeStack", u"Label Index", None))
        self.messageViewer.setHtml(QCoreApplication.translate("NodeStack", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Inter 24pt'; font-size:11pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Segoe UI Variable'; font-size:10pt; color:#666666;\">No MSBT was found...</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Segoe UI Variable'; font-size:10pt; color:#666666;\">Either:</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:"
                        "0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Segoe UI Variable'; font-size:10pt; color:#666666;\">  - Set a valid source path with a configuration loaded </span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Segoe UI Variable'; font-size:10pt; color:#666666;\">  - Define a MSBT override (Message -&gt; Set MSBT override)</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Segoe UI Variable'; font-size:10pt; color:#666666;\">  - A UMSBT language was not set. (Load a configuration with valid languages and set the language in Message -&gt; Set UMSBT language)</span><span style=\" font-family:'Segoe UI Variable'; font-size:12pt; color:#666666;\"> </span></p></body></html>", None))
        self.label_2.setText(QCoreApplication.translate("NodeStack", u"Condition ID", None))
        self.label.setText(QCoreApplication.translate("NodeStack", u"Definition", None))
        self.label_3.setText(QCoreApplication.translate("NodeStack", u"Cases", None))
        self.caseInfoLabel.setText(QCoreApplication.translate("NodeStack", u"Right click the case menu to alter case order", None))
        self.label_12.setText(QCoreApplication.translate("NodeStack", u"Parameters", None))
        self.label_14.setText(QCoreApplication.translate("NodeStack", u" Type", None))
        self.label_5.setText(QCoreApplication.translate("NodeStack", u"Event ID", None))
        self.label_7.setText(QCoreApplication.translate("NodeStack", u"Definition", None))
        self.label_6.setText(QCoreApplication.translate("NodeStack", u"Parameters", None))
        self.label_15.setText(QCoreApplication.translate("NodeStack", u"Parameter Type", None))
        self.label_8.setText(QCoreApplication.translate("NodeStack", u"MSBF", None))
        self.label_16.setText(QCoreApplication.translate("NodeStack", u"MSBF Index", None))
        self.label_19.setText(QCoreApplication.translate("NodeStack", u"Next Node ID", None))
        self.label_17.setText(QCoreApplication.translate("NodeStack", u"Target", None))
        self.msbfIndexSwitch.setText(QCoreApplication.translate("NodeStack", u"Specify MSBF index ", None))
        self.msbfIndexLabel.setText(QCoreApplication.translate("NodeStack", u"<html><head/><body><p><span style=\" font-weight:700;\">Note:</span> Specify the MSBF index for external jumps or explicitly declared local jumps. Some games omit this value for local jumps, while others use an explicit value corresponding to the current file. Toggle this checkbox depending on the game.</p></body></html>", None))
        self.nodeContextPlaceholderLabel.setText(QCoreApplication.translate("NodeStack", u"<html><head/><body><p><br/></p></body></html>", None))
    # retranslateUi

