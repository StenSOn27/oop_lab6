import sys
import random
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, 
    QTableWidget, QTableWidgetItem, QLabel
)

class Object2App(QWidget):
    def __init__(self, n, min_val, max_val):
        super().__init__()
        self.n = n
        self.min_val = min_val
        self.max_val = max_val
        
        self.setWindowTitle("Object 2: Генератор")

        self.setGeometry(420, 100, 320, 400) 
        
        self.init_ui()
        self.process_data()

    def init_ui(self):
        self.layout = QVBoxLayout()
        self.label = QLabel("Генерація даних...")
        self.layout.addWidget(self.label)

        self.table = QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Index (x)", "Value (y)"])
        self.layout.addWidget(self.table)

        self.setLayout(self.layout)

    def process_data(self):
        vector = [random.uniform(self.min_val, self.max_val) for _ in range(self.n)]

        self.table.setRowCount(self.n)
        for i, val in enumerate(vector):
            self.table.setItem(i, 0, QTableWidgetItem(str(i)))
            self.table.setItem(i, 1, QTableWidgetItem(f"{val:.4f}"))

        clipboard_text = "\n".join([f"{val:.6f}" for val in vector])
        clipboard = QApplication.clipboard()
        clipboard.setText(clipboard_text)
        
        self.label.setText(f"Згенеровано {self.n} значень.")

        print("DATA_READY")
        sys.stdout.flush()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    if len(sys.argv) >= 4:
        n = int(sys.argv[1])
        min_v = float(sys.argv[2])
        max_v = float(sys.argv[3])
    else:
        n, min_v, max_v = 5, 0.0, 10.0

    window = Object2App(n, min_v, max_v)
    window.show()
    sys.exit(app.exec())