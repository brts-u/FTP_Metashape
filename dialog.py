# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.8.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

import os

from PySide2.QtCore import (QCoreApplication, QMetaObject)
from PySide2.QtGui import (QFont)
from PySide2.QtWidgets import (QApplication, QCheckBox, QComboBox, QDialog,
                               QFrame, QGridLayout, QHBoxLayout, QLabel,
                               QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
                               QFileDialog)


def split_file_path(full_path):
    directory, filename = os.path.split(full_path)
    name, extension = os.path.splitext(filename)
    return directory, name, extension

def split_directory_path(full_path):
    directory, folder_name = os.path.split(full_path)
    return directory, folder_name

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(536, 379)
        self.horizontalLayout = QHBoxLayout(Dialog)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.pushButton_3 = QPushButton(Dialog)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.gridLayout.addWidget(self.pushButton_3, 6, 1, 1, 1)

        self.lineEdit = QLineEdit(Dialog)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setReadOnly(True)

        self.gridLayout.addWidget(self.lineEdit, 1, 0, 1, 1)

        self.lineEdit_2 = QLineEdit(Dialog)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setReadOnly(True)

        self.gridLayout.addWidget(self.lineEdit_2, 4, 0, 1, 1)

        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 2)

        self.label_2 = QLabel(Dialog)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 3, 0, 1, 2)

        self.line_2 = QFrame(Dialog)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.HLine)
        self.line_2.setFrameShadow(QFrame.Sunken)

        self.gridLayout.addWidget(self.line_2, 7, 0, 1, 2)

        self.label_4 = QLabel(Dialog)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 8, 0, 1, 2)

        self.lineEdit_4 = QLineEdit(Dialog)
        self.lineEdit_4.setObjectName(u"lineEdit_4")
        self.lineEdit_4.setReadOnly(True)

        self.gridLayout.addWidget(self.lineEdit_4, 9, 0, 1, 1)

        self.pushButton_4 = QPushButton(Dialog)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.gridLayout.addWidget(self.pushButton_4, 9, 1, 1, 1)

        self.pushButton_2 = QPushButton(Dialog)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.gridLayout.addWidget(self.pushButton_2, 4, 1, 1, 1)

        self.pushButton = QPushButton(Dialog)
        self.pushButton.setObjectName(u"pushButton")

        self.gridLayout.addWidget(self.pushButton, 1, 1, 1, 1)

        self.label_3 = QLabel(Dialog)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 5, 0, 1, 2)

        self.lineEdit_3 = QLineEdit(Dialog)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setReadOnly(True)

        self.gridLayout.addWidget(self.lineEdit_3, 6, 0, 1, 1)

        self.line = QFrame(Dialog)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.HLine)
        self.line.setFrameShadow(QFrame.Sunken)

        self.gridLayout.addWidget(self.line, 2, 0, 1, 2)

        self.line_4 = QFrame(Dialog)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setFrameShape(QFrame.HLine)
        self.line_4.setFrameShadow(QFrame.Sunken)

        self.gridLayout.addWidget(self.line_4, 13, 0, 1, 2)

        self.line_3 = QFrame(Dialog)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.HLine)
        self.line_3.setFrameShadow(QFrame.Sunken)

        self.gridLayout.addWidget(self.line_3, 10, 0, 1, 2)

        self.label_5 = QLabel(Dialog)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 11, 0, 1, 2)

        self.comboBox = QComboBox(Dialog)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")

        self.gridLayout.addWidget(self.comboBox, 12, 0, 1, 2)

        self.comboBox_3 = QComboBox(Dialog)
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.setObjectName(u"comboBox_3")

        self.gridLayout.addWidget(self.comboBox_3, 18, 0, 1, 1)

        self.checkBox_2 = QCheckBox(Dialog)
        self.checkBox_2.setObjectName(u"checkBox_2")

        self.gridLayout.addWidget(self.checkBox_2, 17, 0, 1, 2)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 16, 1, 1, 1)

        self.pushButton_5 = QPushButton(Dialog)
        self.pushButton_5.setObjectName(u"pushButton_5")

        self.gridLayout.addWidget(self.pushButton_5, 20, 0, 1, 2)

        self.comboBox_2 = QComboBox(Dialog)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.gridLayout.addWidget(self.comboBox_2, 16, 0, 1, 1)

        self.label_6 = QLabel(Dialog)
        self.label_6.setObjectName(u"label_6")
        font = QFont()
        font.setPointSize(10)
        self.label_6.setFont(font)

        self.gridLayout.addWidget(self.label_6, 14, 0, 1, 2)

        self.checkBox_3 = QCheckBox(Dialog)
        self.checkBox_3.setObjectName(u"checkBox_3")

        self.gridLayout.addWidget(self.checkBox_3, 18, 1, 1, 1)

        self.checkBox = QCheckBox(Dialog)
        self.checkBox.setObjectName(u"checkBox")

        self.gridLayout.addWidget(self.checkBox, 15, 0, 1, 2)

        self.line_5 = QFrame(Dialog)
        self.line_5.setObjectName(u"line_5")
        self.line_5.setFrameShape(QFrame.HLine)
        self.line_5.setFrameShadow(QFrame.Sunken)

        self.gridLayout.addWidget(self.line_5, 19, 0, 1, 2)


        self.horizontalLayout.addLayout(self.gridLayout)


        self.retranslateUi(Dialog)

        self.comboBox.setCurrentIndex(1)
        self.comboBox_3.setCurrentIndex(1)
        self.comboBox_2.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(Dialog)
    # setupUi


    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.pushButton_3.setText(QCoreApplication.translate("Dialog", u"Wybierz układ", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Wybierz folder ze zdjęciami", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Wybierz plik CVS/TXT z osnową", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Wybierz układ odniesienia produktów wynikowych", None))
        self.pushButton_4.setText(QCoreApplication.translate("Dialog", u"Wybierz układ", None))
        self.pushButton_2.setText(QCoreApplication.translate("Dialog", u"Wybierz plik", None))
        self.pushButton.setText(QCoreApplication.translate("Dialog", u"Wybierz folder", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"Wybierz układ odniesienia osnowy", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"Wybierz jakość orientacji zdjęć", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("Dialog", u"Highest", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("Dialog", u"High", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("Dialog", u"Medium", None))
        self.comboBox.setItemText(3, QCoreApplication.translate("Dialog", u"Low", None))
        self.comboBox.setItemText(4, QCoreApplication.translate("Dialog", u"Lowest", None))

        self.comboBox.setCurrentText(QCoreApplication.translate("Dialog", u"High", None))
        self.comboBox_3.setItemText(0, QCoreApplication.translate("Dialog", u"Ultra High", None))
        self.comboBox_3.setItemText(1, QCoreApplication.translate("Dialog", u"High", None))
        self.comboBox_3.setItemText(2, QCoreApplication.translate("Dialog", u"Medium", None))
        self.comboBox_3.setItemText(3, QCoreApplication.translate("Dialog", u"Low", None))
        self.comboBox_3.setItemText(4, QCoreApplication.translate("Dialog", u"Lowest", None))

        self.comboBox_3.setCurrentText(QCoreApplication.translate("Dialog", u"High", None))
        self.checkBox_2.setText(QCoreApplication.translate("Dialog", u"Model mesh w jakości:", None))
        self.pushButton_5.setText(QCoreApplication.translate("Dialog", u"Uruchom program", None))
        self.comboBox_2.setItemText(0, QCoreApplication.translate("Dialog", u"Ultra High", None))
        self.comboBox_2.setItemText(1, QCoreApplication.translate("Dialog", u"High", None))
        self.comboBox_2.setItemText(2, QCoreApplication.translate("Dialog", u"Medium", None))
        self.comboBox_2.setItemText(3, QCoreApplication.translate("Dialog", u"Low", None))
        self.comboBox_2.setItemText(4, QCoreApplication.translate("Dialog", u"Lowest", None))

        self.comboBox_2.setCurrentText(QCoreApplication.translate("Dialog", u"High", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"Wybierz produkty do wygenerowania", None))
        self.checkBox_3.setText(QCoreApplication.translate("Dialog", u"Z teksturami", None))
        self.checkBox.setText(QCoreApplication.translate("Dialog", u"Gęsta chmura punktów w jakości:", None))
    # retranslateUi

# demo
if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    Dialog = QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())