import sys
from ui.design import Ui_MainWindow
from ui.mydialog import Ui_Dialog
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QFileDialog,
    QDialog,
    QTreeWidgetItem,
)
from pathlib import Path
import os

class mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Track current directory as a Path object
        self.p = Path.cwd()
        self.ui.label_3.setText(self.p.name)

        # Initial populate
        self.test()

        self.ui.pushButton.setFocus()

        # Connect signals
        self.ui.pushButton.clicked.connect(self.handleOpen)

        self.ui.listWidget.currentItemChanged.connect(self.selected_folder)
        self.ui.pushButton_3_createfile.clicked.connect(self.create_file)
        self.ui.pushButton_2_createfolder.clicked.connect(self.create_folder)

        self.ui.pushButton_4_delete.clicked.connect(self.delete)

        self.ui.listWidget_2.currentItemChanged.connect(self.select_file_info)

    def handleOpen(self):
        folder_path = QFileDialog.getExistingDirectory(
            self, caption="Choose Output Directory", dir=str(self.p)
        )
        if folder_path:
            self.p = Path(folder_path)
            self.ui.label_3.setText(self.p.name)
            self.test()

    def selected_folder(self, cur, prev):
        if cur is None:
            return

        folder_name = cur.text()

        # Handle going up one directory level
        if folder_name == "..":
            # self.p.parent moves up one folder level
            if self.p.parent != self.p:  # Prevent going above root directory
                self.p = self.p.parent
                # print(self.p.parent)
                self.ui.label_3.setText(self.p.name)
                self.test()
            return

        # Handle moving deeper into a selected folder
        new_path = self.p / folder_name
        if new_path.is_dir():
            self.p = new_path
            self.ui.label_3.setText(self.p.name)
            self.test()

    def test(self):
        # self.ui.listWidget.blockSignals(True)

        self.ui.listWidget.clear()
        self.ui.listWidget_2.clear()

        # Add fixed "Go Back" item at index 0 if not at the root directory
        if self.p.parent != self.p:
            self.ui.listWidget.addItem("..")

        try:
            for x in self.p.iterdir():
                if x.is_dir():
                    self.ui.listWidget.addItem(x.name)
                elif x.is_file():
                    self.ui.listWidget_2.addItem(x.name)

            self.ui.listWidget.setCurrentItem(None)

        except FileNotFoundError as e:
            print(f"Path error: {e}")

        # self.ui.listWidget.blockSignals(False)

    def create_folder(self):
        dialog = QDialog(self)
        dialog_ui = Ui_Dialog()
        dialog_ui.setupUi(dialog)

        # 1. Update UI labels for clarity
        dialog.setWindowTitle("Create New Folder")
        dialog_ui.label.setText("Folder Name:")

        # 2. Connect the OK/Cancel buttons to the QDialog built-in slots
        dialog_ui.pushButton_ok.clicked.connect(dialog.accept)
        dialog_ui.pushButton_2_cancel.clicked.connect(dialog.reject)

        # 3. Handle result on accept
        if dialog.exec() == QDialog.Accepted:
            folder_name = dialog_ui.lineEdit.text().strip()
            if folder_name:
                new_folder = self.p / folder_name
                try:
                    new_folder.mkdir(exist_ok=False)
                    self.test()  # Refresh the UI lists
                except FileExistsError:
                    print(f"Folder '{folder_name}' already exists.")
                except Exception as e:
                    print(f"Error creating folder: {e}")

    def create_file(self):
        dialog = QDialog(self)
        dialog_ui = Ui_Dialog()
        dialog_ui.setupUi(dialog)

        # 1. Update UI labels
        dialog.setWindowTitle("Create New File")
        dialog_ui.label.setText("File Name:")

        # 2. Connect the OK/Cancel buttons
        dialog_ui.pushButton_ok.clicked.connect(dialog.accept)
        dialog_ui.pushButton_2_cancel.clicked.connect(dialog.reject)

        # 3. Handle result on accept
        if dialog.exec() == QDialog.Accepted:
            file_name = dialog_ui.lineEdit.text().strip()
            if file_name:
                new_file = self.p / file_name
                try:
                    new_file.touch(exist_ok=False)
                    self.test()  # Refresh the UI lists
                except FileExistsError:
                    print(f"File '{file_name}' already exists.")
                except Exception as e:
                    print(f"Error creating file: {e}")

    def delete(self):
        try:
            selected_file = self.ui.listWidget_2.currentItem()
            currentpath = self.p / selected_file.text()
            currentpath.unlink(missing_ok=True)
            self.test()
        except AttributeError as e:
            print(e)

    def select_file_info(self, current, prev):
        if current:
            fileinfo = os.stat(self.p / current.text())
            filesize = os.stat(self.p / current.text()).st_size
            human_readable_size = self._format_file_size(filesize)
            self.ui.label_filesize_2.setText(human_readable_size)
            # self.ui.label_type_2.setText()
            
    def _format_file_size(self, size_bytes):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.2f} TB"
            


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = mainwindow()
    window.show()
    sys.exit(app.exec())
