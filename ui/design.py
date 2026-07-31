# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'design.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QListWidget,
    QListWidgetItem, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSplitter, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(490, 600)
        MainWindow.setAcceptDrops(False)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.listWidget_2 = QListWidget(self.centralwidget)
        self.listWidget_2.setObjectName(u"listWidget_2")
        self.listWidget_2.setGeometry(QRect(120, 40, 161, 491))
        self.listWidget_2.setMaximumSize(QSize(400, 16777215))
        self.listWidget = QListWidget(self.centralwidget)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setEnabled(True)
        self.listWidget.setGeometry(QRect(10, 40, 100, 489))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.listWidget.sizePolicy().hasHeightForWidth())
        self.listWidget.setSizePolicy(sizePolicy)
        self.listWidget.setMinimumSize(QSize(0, 0))
        self.listWidget.setMaximumSize(QSize(100, 16777215))
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(260, 10, 86, 14))
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(10, 10, 171, 16))
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(290, 40, 191, 111))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_filesize = QLabel(self.horizontalLayoutWidget)
        self.label_filesize.setObjectName(u"label_filesize")

        self.verticalLayout.addWidget(self.label_filesize)

        self.label_type = QLabel(self.horizontalLayoutWidget)
        self.label_type.setObjectName(u"label_type")

        self.verticalLayout.addWidget(self.label_type)

        self.label_location = QLabel(self.horizontalLayoutWidget)
        self.label_location.setObjectName(u"label_location")

        self.verticalLayout.addWidget(self.label_location)

        self.label_date_created = QLabel(self.horizontalLayoutWidget)
        self.label_date_created.setObjectName(u"label_date_created")

        self.verticalLayout.addWidget(self.label_date_created)

        self.label_date_modified = QLabel(self.horizontalLayoutWidget)
        self.label_date_modified.setObjectName(u"label_date_modified")

        self.verticalLayout.addWidget(self.label_date_modified)


        self.horizontalLayout.addLayout(self.verticalLayout)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_filesize_2 = QLabel(self.horizontalLayoutWidget)
        self.label_filesize_2.setObjectName(u"label_filesize_2")

        self.verticalLayout_2.addWidget(self.label_filesize_2)

        self.label_type_2 = QLabel(self.horizontalLayoutWidget)
        self.label_type_2.setObjectName(u"label_type_2")

        self.verticalLayout_2.addWidget(self.label_type_2)

        self.label_location_2 = QLabel(self.horizontalLayoutWidget)
        self.label_location_2.setObjectName(u"label_location_2")

        self.verticalLayout_2.addWidget(self.label_location_2)

        self.label_date_created_2 = QLabel(self.horizontalLayoutWidget)
        self.label_date_created_2.setObjectName(u"label_date_created_2")

        self.verticalLayout_2.addWidget(self.label_date_created_2)

        self.label_date_modified_2 = QLabel(self.horizontalLayoutWidget)
        self.label_date_modified_2.setObjectName(u"label_date_modified_2")

        self.verticalLayout_2.addWidget(self.label_date_modified_2)


        self.horizontalLayout.addLayout(self.verticalLayout_2)

        self.horizontalLayoutWidget_2 = QWidget(self.centralwidget)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(290, 180, 191, 111))
        self.horizontalLayout_3 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_filesize_5 = QLabel(self.horizontalLayoutWidget_2)
        self.label_filesize_5.setObjectName(u"label_filesize_5")

        self.verticalLayout_5.addWidget(self.label_filesize_5)

        self.label_type_5 = QLabel(self.horizontalLayoutWidget_2)
        self.label_type_5.setObjectName(u"label_type_5")

        self.verticalLayout_5.addWidget(self.label_type_5)

        self.label_location_5 = QLabel(self.horizontalLayoutWidget_2)
        self.label_location_5.setObjectName(u"label_location_5")

        self.verticalLayout_5.addWidget(self.label_location_5)

        self.label_date_created_5 = QLabel(self.horizontalLayoutWidget_2)
        self.label_date_created_5.setObjectName(u"label_date_created_5")

        self.verticalLayout_5.addWidget(self.label_date_created_5)

        self.label_date_modified_5 = QLabel(self.horizontalLayoutWidget_2)
        self.label_date_modified_5.setObjectName(u"label_date_modified_5")

        self.verticalLayout_5.addWidget(self.label_date_modified_5)


        self.horizontalLayout_3.addLayout(self.verticalLayout_5)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_filesize_6 = QLabel(self.horizontalLayoutWidget_2)
        self.label_filesize_6.setObjectName(u"label_filesize_6")

        self.verticalLayout_6.addWidget(self.label_filesize_6)

        self.label_type_6 = QLabel(self.horizontalLayoutWidget_2)
        self.label_type_6.setObjectName(u"label_type_6")

        self.verticalLayout_6.addWidget(self.label_type_6)

        self.label_location_6 = QLabel(self.horizontalLayoutWidget_2)
        self.label_location_6.setObjectName(u"label_location_6")

        self.verticalLayout_6.addWidget(self.label_location_6)

        self.label_date_created_6 = QLabel(self.horizontalLayoutWidget_2)
        self.label_date_created_6.setObjectName(u"label_date_created_6")

        self.verticalLayout_6.addWidget(self.label_date_created_6)

        self.label_date_modified_6 = QLabel(self.horizontalLayoutWidget_2)
        self.label_date_modified_6.setObjectName(u"label_date_modified_6")

        self.verticalLayout_6.addWidget(self.label_date_modified_6)


        self.horizontalLayout_3.addLayout(self.verticalLayout_6)

        self.splitter = QSplitter(self.centralwidget)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setGeometry(QRect(10, 540, 471, 23))
        self.splitter.setOrientation(Qt.Horizontal)
        self.pushButton_5 = QPushButton(self.splitter)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.splitter.addWidget(self.pushButton_5)
        self.pushButton_4_delete = QPushButton(self.splitter)
        self.pushButton_4_delete.setObjectName(u"pushButton_4_delete")
        self.splitter.addWidget(self.pushButton_4_delete)
        self.pushButton_3_createfile = QPushButton(self.splitter)
        self.pushButton_3_createfile.setObjectName(u"pushButton_3_createfile")
        self.splitter.addWidget(self.pushButton_3_createfile)
        self.pushButton_2_createfolder = QPushButton(self.splitter)
        self.pushButton_2_createfolder.setObjectName(u"pushButton_2_createfolder")
        self.splitter.addWidget(self.pushButton_2_createfolder)
        self.pushButton = QPushButton(self.splitter)
        self.pushButton.setObjectName(u"pushButton")
        self.splitter.addWidget(self.pushButton)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 490, 21))
        MainWindow.setMenuBar(self.menubar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Files", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"folder name", None))
        self.label_filesize.setText(QCoreApplication.translate("MainWindow", u"file size:", None))
        self.label_type.setText(QCoreApplication.translate("MainWindow", u"type:", None))
        self.label_location.setText(QCoreApplication.translate("MainWindow", u"location:", None))
        self.label_date_created.setText(QCoreApplication.translate("MainWindow", u"Date Created:", None))
        self.label_date_modified.setText(QCoreApplication.translate("MainWindow", u"Date Modified:", None))
        self.label_filesize_2.setText("")
        self.label_type_2.setText("")
        self.label_location_2.setText("")
        self.label_date_created_2.setText("")
        self.label_date_modified_2.setText("")
        self.label_filesize_5.setText(QCoreApplication.translate("MainWindow", u"folder size:", None))
        self.label_type_5.setText(QCoreApplication.translate("MainWindow", u"type:", None))
        self.label_location_5.setText(QCoreApplication.translate("MainWindow", u"location:", None))
        self.label_date_created_5.setText(QCoreApplication.translate("MainWindow", u"Date Created:", None))
        self.label_date_modified_5.setText(QCoreApplication.translate("MainWindow", u"Date Modified:", None))
        self.label_filesize_6.setText("")
        self.label_type_6.setText("")
        self.label_location_6.setText("")
        self.label_date_created_6.setText("")
        self.label_date_modified_6.setText("")
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"Rename", None))
        self.pushButton_4_delete.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.pushButton_3_createfile.setText(QCoreApplication.translate("MainWindow", u"Create file", None))
        self.pushButton_2_createfolder.setText(QCoreApplication.translate("MainWindow", u"Create folder", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Open", None))
    # retranslateUi

