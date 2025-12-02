import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class Object3App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Object 3: Графік")
        self.setGeometry(900, 200, 600, 500)
        
        self.init_ui()
        self.read_and_plot()

    def init_ui(self):
        self.layout = QVBoxLayout()
        self.label = QLabel("Отримання даних...")
        self.layout.addWidget(self.label)
        
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.layout.addWidget(self.canvas)
        
        self.setLayout(self.layout)

    def read_and_plot(self):
        clipboard = QApplication.clipboard()
        text_data = clipboard.text()

        if not text_data:
            self.label.setText("Помилка: Clipboard порожній!")
            return

        try:
            y_values = [float(x) for x in text_data.split('\n') if x.strip()]
            x_values = list(range(len(y_values)))

            ax = self.figure.add_subplot(111)
            ax.clear()
            ax.plot(x_values, y_values, marker='o', linestyle='-', color='red')

            ax.set_title(f"Графік вектора ({len(y_values)} точок)")
            ax.set_xlabel("Індекс (x)")
            ax.set_ylabel("Значення (y)")
            ax.grid(True)
            
            self.canvas.draw()
            self.label.setText("Графік побудовано успішно.")
            
        except ValueError:
            self.label.setText("Помилка: Дані в Clipboard не є числами!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Object3App()
    window.show()
    sys.exit(app.exec())