from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QFrame
)

class StatusCard(QFrame):

    def __init__(self, title, color):

        super().__init__()

        self.setObjectName("statusCard")

        layout = QVBoxLayout(self)

        self.value = QLabel("--")
        self.value.setStyleSheet(
            f"color: {color}; font-size: 28px;"
            "font-weight: bold;"
        )

        self.label = QLabel(title)
        self.label.setObjectName("cardLabel")

        layout.addWidget(self.value)
        layout.addWidget(self.label)

    def set_value(self, value):
        self.value.setText(str(value))