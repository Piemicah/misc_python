from PyQt5.QtWidgets import QMainWindow, QApplication, QMessageBox
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from hypothesis_ui import Ui_MainWindow
import matplotlib.pyplot as plt
from scipy import stats as st
import numpy as np
from hypothesis import ZTest

app = QApplication([])


class HypoTest(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        width = self.width()
        height = self.height()
        self.setFixedSize(width, height)
        self.ui.typeCombo.setCurrentIndex(-1)
        self.ui.btnTest.clicked.connect(self.testHandler)

    def testHandler(self):
        r = 160 / 255
        g = 210 / 255
        b = 160 / 255
        fig = plt.figure(facecolor=(r, g, b))
        try:

            m0 = float(self.ui.mu0Field.text())
            m1 = float(self.ui.mu1Filed.text())
            std = float(self.ui.stdField.text())
            n = int(self.ui.sizeField.text())
            cl = float(self.ui.clField.text())
            test_type = self.ui.typeCombo.currentText()
            z = ZTest(m1, std, m0, n, cl, test_type)
            z.plot()
        except Exception as ex:
            QMessageBox.information(
                self, "Ommisor Error", "All Parameters must be provided!"
            )
            return

        canvas = FigureCanvasQTAgg(fig)
        existingWidget = self.ui.canvasLayout.itemAt(0)

        if existingWidget:
            existingPlot = self.ui.canvasLayout.itemAt(0).widget()
            self.ui.canvasLayout.removeWidget(existingPlot)
        self.ui.canvasLayout.addWidget(canvas)
        self.ui.analysisDisplay.setPlainText(str(z))


if __name__ == "__main__":
    win = HypoTest()
    win.show()
    app.exec_()
