import os
import shutil
from file_organizer_ui import Ui_MainWindow
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QApplication, QFileDialog


app = QApplication([])


class Organizer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui_setups()
        self.mydir = os.getcwd().replace("\\", "/")
        self.setTitle()

    def ui_setups(self):
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setFixedSize(725, 537)
        self.ui.label.setStyleSheet("font-weight:bold")
        self.ui.btn_dir.clicked.connect(self.select_directory)
        self.ui.btn_organize.clicked.connect(self.organize_handler)
        self.show()

    def setTitle(self):
        self.setWindowTitle(f"FILE ORGANIZER 1.0  path={self.mydir}")

    def select_directory(self):
        self.mydir = (
            QFileDialog.getExistingDirectoryUrl(self, "Select Directory")
            .path()
            .lstrip("/")
        )
        if self.mydir != "":
            self.setTitle()
        while self.is_current():
            QMessageBox.warning(
                self,
                "Directory Warning",
                "You must select a directory other than current",
            )

            self.mydir = (
                QFileDialog.getExistingDirectoryUrl(self, "Select Directory")
                .path()
                .lstrip("/")
            )

    def is_current(self):
        return self.mydir == os.getcwd().replace("\\", "/")

    def organise_format(self, file, format_folder):
        filepath = f"{self.mydir}/{file}"
        folder = os.path.join(self.mydir, format_folder)
        if not os.path.exists(folder):
            os.mkdir(folder)
        dest = f"{self.mydir}/{format_folder}/{file}"
        shutil.move(filepath, dest)

    def organize_handler(self):
        if self.mydir == "":
            self.mydir = os.getcwd().replace("\\", "/")

        if self.is_current():
            QMessageBox.warning(
                self,
                "Directory Warning",
                "You cannot organize the directory where the File Organizer is located.\nSelect another directory",
            )
            return
        files = os.listdir(self.mydir)
        image_formats = [
            "jpeg",
            "jpg",
            "png",
            "tiff",
            "tga",
            "bmp",
            "webp",
            "ico",
            "svg",
            "gif",
        ]
        video_formats = [
            "mp4",
            "mkv",
            "avi",
            "wmv",
            "webm",
            "avchd",
            "flv",
            "asf",
            "3gp",
        ]
        doc_formats = ["doc", "docx", "txt", "pdf", "xlsx", "pptx", "epub", "csv"]
        audio_formats = [
            "mp3",
            "m4a",
            "wav",
            "aiff",
            "ogg",
            "aac",
            "wma",
        ]
        compressed_formats = ["rar", "zip", "tgz", "7z", "arj", "xz", "arc"]
        program_formats = ["exe", "msi"]
        scripts_formats = [
            "cpp",
            "py",
            "cs",
            "java",
            "c",
            "h",
            "css",
            "js",
            "ts",
            "json",
            "jsx",
            "tsx",
            "ipynb",
            "sql",
        ]
        web_formats = ["html", "htm"]

        folder_names = [
            "Images",
            "Videos",
            "Documents",
            "Folders",
            "Others",
            "Music",
            "Compressed",
            "Programs",
            "Scripts",
            "Websites",
            "Shortcuts",
        ]

        for file in files:
            format = file.split(".")[-1]
            try:
                if format.lower() in image_formats:
                    self.organise_format(file, "Images")
                if format.lower() in video_formats:
                    self.organise_format(file, "Videos")
                if format.lower() in doc_formats:
                    self.organise_format(file, "Documents")
                if format.lower() in audio_formats:
                    self.organise_format(file, "Music")
                if format.lower() in compressed_formats:
                    self.organise_format(file, "Compressed")
                if format.lower() in program_formats:
                    self.organise_format(file, "Programs")
                if format.lower() in scripts_formats:
                    self.organise_format(file, "Scripts")
                if format.lower() in web_formats:
                    self.organise_format(file, "Websites")
                if format.lower() == "lnk":
                    self.organise_format(file, "Shortcuts")

                # This section takes care of Folders and formats not listed in the code
                filepath = f"{self.mydir}/{file}"
                if os.path.isdir(filepath) and file not in folder_names:
                    self.organise_format(file, "Folders")
                if os.path.isfile(filepath):
                    self.organise_format(file, "Others")
            except Exception as ex:
                QMessageBox.critical(self, "Transfer error", str(ex))
                return
        QMessageBox.information(
            self, "Success Info", "Directory Successfully Organized!"
        )


if __name__ == "__main__":
    win = Organizer()
    app.exec()
