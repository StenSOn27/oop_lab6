import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget,
    QVBoxLayout, QLabel, 
    QLineEdit, QPushButton, QMessageBox
)
from PyQt6.QtCore import QProcess

class ManagerApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lab 6: Manager (Варіант 3)")
        self.setGeometry(100, 100, 300, 280)

        self.proc_obj2 = None
        self.proc_obj3 = None

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Кількість елементів (n):"))
        self.input_n = QLineEdit("10")
        layout.addWidget(self.input_n)

        layout.addWidget(QLabel("Min значення:"))
        self.input_min = QLineEdit("0.0")
        layout.addWidget(self.input_min)

        layout.addWidget(QLabel("Max значення:"))
        self.input_max = QLineEdit("100.0")
        layout.addWidget(self.input_max)

        self.btn_run = QPushButton("Виконати")
        self.btn_run.clicked.connect(self.run_system)
        layout.addWidget(self.btn_run)
        
        self.status_label = QLabel("Статус: Очікування")
        self.status_label.setStyleSheet("color: gray;")
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def run_system(self):
        try:
            n = self.input_n.text()
            min_val = self.input_min.text()
            max_val = self.input_max.text()
            int(n); float(min_val); float(max_val)
        except ValueError:
            QMessageBox.critical(self, "Помилка", "Будь ласка, введіть коректні числа!")
            return

        self.close_subprocesses()

        self.proc_obj2 = QProcess()

        self.proc_obj2.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        
        self.proc_obj2.readyReadStandardOutput.connect(self.on_obj2_message)
        
        self.status_label.setText("Статус: Запущено Object2...")
        self.status_label.setStyleSheet("color: blue;")
        
        self.proc_obj2.start(sys.executable, ["object2.py", n, min_val, max_val])

    def on_obj2_message(self):
        raw_data = self.proc_obj2.readAllStandardOutput().data()

        try:
            text = raw_data.decode('utf-8', errors='ignore').strip()
        except Exception:
            text = str(raw_data)

        print(f"[Object2 says]: {text}")

        if "DATA_READY" in text:
            self.status_label.setText("Статус: Дані отримано! Запуск графіка...")
            self.status_label.setStyleSheet("color: green;")
            self.launch_object3()

    def launch_object3(self):
        self.proc_obj3 = QProcess()
        self.proc_obj3.start(sys.executable, ["object3.py"])

    def close_subprocesses(self):
        if self.proc_obj2 and self.proc_obj2.state() == QProcess.ProcessState.Running:
            self.proc_obj2.terminate()
        if self.proc_obj3 and self.proc_obj3.state() == QProcess.ProcessState.Running:
            self.proc_obj3.terminate()

    def closeEvent(self, event):
        self.close_subprocesses()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ManagerApp()
    window.show()
    sys.exit(app.exec())