import sys
from ui.design import Ui_MainWindow
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog
from pathlib import Path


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


    


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = mainwindow()
    window.show()
    sys.exit(app.exec())