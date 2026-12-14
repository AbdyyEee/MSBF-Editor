# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'config_widget.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QAbstractScrollArea, QApplication, QComboBox,
    QHBoxLayout, QHeaderView, QListView, QPushButton,
    QSizePolicy, QTreeView, QVBoxLayout, QWidget)

from PySide6Qlementine import (Label, SegmentedControl)
from . import icons_rc

class Ui_ConfigWidget(object):
    def setupUi(self, ConfigWidget):
        if not ConfigWidget.objectName():
            ConfigWidget.setObjectName(u"ConfigWidget")
        ConfigWidget.resize(570, 506)
        self.horizontalLayout = QHBoxLayout(ConfigWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.widget_2 = QWidget(ConfigWidget)
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout_3 = QVBoxLayout(self.widget_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.configLabel = Label(self.widget_2)
        self.configLabel.setObjectName(u"configLabel")
        font = QFont()
        font.setPointSize(12)
        self.configLabel.setFont(font)

        self.verticalLayout_3.addWidget(self.configLabel)

        self.loadedLabel = Label(self.widget_2)
        self.loadedLabel.setObjectName(u"loadedLabel")

        self.verticalLayout_3.addWidget(self.loadedLabel)

        self.configControl = SegmentedControl(self.widget_2)
        self.configControl.setObjectName(u"configControl")

        self.verticalLayout_3.addWidget(self.configControl)

        self.configList = QListView(self.widget_2)
        self.configList.setObjectName(u"configList")

        self.verticalLayout_3.addWidget(self.configList)

        self.widget_4 = QWidget(self.widget_2)
        self.widget_4.setObjectName(u"widget_4")
        self.horizontalLayout_3 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.downloadButton = QPushButton(self.widget_4)
        self.downloadButton.setObjectName(u"downloadButton")
        icon = QIcon()
        icon.addFile(u":/icons/icons/download.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.downloadButton.setIcon(icon)

        self.horizontalLayout_3.addWidget(self.downloadButton)


        self.verticalLayout_3.addWidget(self.widget_4)

        self.widget_3 = QWidget(self.widget_2)
        self.widget_3.setObjectName(u"widget_3")
        self.horizontalLayout_2 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.openDirectoryButton = QPushButton(self.widget_3)
        self.openDirectoryButton.setObjectName(u"openDirectoryButton")

        self.horizontalLayout_2.addWidget(self.openDirectoryButton)

        self.generateButton = QPushButton(self.widget_3)
        self.generateButton.setObjectName(u"generateButton")

        self.horizontalLayout_2.addWidget(self.generateButton)

        self.setButton = QPushButton(self.widget_3)
        self.setButton.setObjectName(u"setButton")
        self.setButton.setAutoDefault(True)

        self.horizontalLayout_2.addWidget(self.setButton)


        self.verticalLayout_3.addWidget(self.widget_3)


        self.horizontalLayout.addWidget(self.widget_2)

        self.widget = QWidget(ConfigWidget)
        self.widget.setObjectName(u"widget")
        self.verticalLayout_5 = QVBoxLayout(self.widget)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.projectLabel = Label(self.widget)
        self.projectLabel.setObjectName(u"projectLabel")
        font1 = QFont()
        font1.setPointSize(11)
        self.projectLabel.setFont(font1)

        self.verticalLayout_5.addWidget(self.projectLabel)

        self.projectCombo = QComboBox(self.widget)
        self.projectCombo.setObjectName(u"projectCombo")

        self.verticalLayout_5.addWidget(self.projectCombo)

        self.nodeConfigLabel = Label(self.widget)
        self.nodeConfigLabel.setObjectName(u"nodeConfigLabel")
        self.nodeConfigLabel.setFont(font1)

        self.verticalLayout_5.addWidget(self.nodeConfigLabel)

        self.nodeConfigCombo = QComboBox(self.widget)
        self.nodeConfigCombo.setObjectName(u"nodeConfigCombo")

        self.verticalLayout_5.addWidget(self.nodeConfigCombo)

        self.languageLabel = Label(self.widget)
        self.languageLabel.setObjectName(u"languageLabel")
        self.languageLabel.setFont(font1)

        self.verticalLayout_5.addWidget(self.languageLabel)

        self.languageCombo = QComboBox(self.widget)
        self.languageCombo.setObjectName(u"languageCombo")

        self.verticalLayout_5.addWidget(self.languageCombo)

        self.definitionLabel = Label(self.widget)
        self.definitionLabel.setObjectName(u"definitionLabel")
        self.definitionLabel.setFont(font1)

        self.verticalLayout_5.addWidget(self.definitionLabel)

        self.definitionControl = SegmentedControl(self.widget)
        self.definitionControl.setObjectName(u"definitionControl")

        self.verticalLayout_5.addWidget(self.definitionControl)

        self.definitionTree = QTreeView(self.widget)
        self.definitionTree.setObjectName(u"definitionTree")
        self.definitionTree.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustToContentsOnFirstShow)
        self.definitionTree.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        self.verticalLayout_5.addWidget(self.definitionTree)

        self.applyButton = QPushButton(self.widget)
        self.applyButton.setObjectName(u"applyButton")

        self.verticalLayout_5.addWidget(self.applyButton)


        self.horizontalLayout.addWidget(self.widget)


        self.retranslateUi(ConfigWidget)

        self.downloadButton.setDefault(True)
        self.setButton.setDefault(True)
        self.applyButton.setDefault(True)


        QMetaObject.connectSlotsByName(ConfigWidget)
    # setupUi

    def retranslateUi(self, ConfigWidget):
        ConfigWidget.setWindowTitle(QCoreApplication.translate("ConfigWidget", u"Form", None))
        self.configLabel.setText(QCoreApplication.translate("ConfigWidget", u"Configs", None))
        self.loadedLabel.setText(QCoreApplication.translate("ConfigWidget", u"Loaded: ", None))
        self.downloadButton.setText(QCoreApplication.translate("ConfigWidget", u"Download", None))
        self.openDirectoryButton.setText(QCoreApplication.translate("ConfigWidget", u"Open Directory", None))
        self.generateButton.setText(QCoreApplication.translate("ConfigWidget", u"Generate", None))
        self.setButton.setText(QCoreApplication.translate("ConfigWidget", u"Set", None))
        self.projectLabel.setText(QCoreApplication.translate("ConfigWidget", u"Projects", None))
        self.nodeConfigLabel.setText(QCoreApplication.translate("ConfigWidget", u"Node Configs", None))
        self.languageLabel.setText(QCoreApplication.translate("ConfigWidget", u"UMSBT Languages", None))
        self.definitionLabel.setText(QCoreApplication.translate("ConfigWidget", u"Definitions", None))
        self.applyButton.setText(QCoreApplication.translate("ConfigWidget", u"Apply", None))
    # retranslateUi

