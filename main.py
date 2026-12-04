import sys
from datetime import datetime
from api import FeedSlave
from statuscard import StatusCard
from PySide6.QtCore import QThread, QTimer, Signal, Qt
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

REFRESH_INTERVAL = 15000

class HMI(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("MTA Operations Monitor")
        self.resize(1200, 750)

        self.worker = None

        self.create_interface()
        self.apply_styles()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_data)
        self.timer.start(REFRESH_INTERVAL)

        self.update_data()

    def create_interface(self):

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(15)

        # Header

        header = QHBoxLayout()

        title = QLabel("MTA OPERATIONS MONITOR")
        title.setObjectName("mainTitle")

        self.system_status = QLabel("CONNECTING")
        self.system_status.setObjectName("systemStatus")

        header.addWidget(title)
        header.addStretch()
        header.addWidget(self.system_status)

        main_layout.addLayout(header)

        # Status Card

        cards_layout = QHBoxLayout()

        self.trip_card = StatusCard(
            "TRIP UPDATES", "#4ADE80"
        )

        self.vehicle_card = StatusCard(
            "VEHICLE POSITIONS", "#38BDF8"
        )

        self.alert_card = StatusCard(
            "SERVICE ALERTS", "#FBBF24"
        )

        cards_layout.addWidget(self.trip_card)
        cards_layout.addWidget(self.vehicle_card)
        cards_layout.addWidget(self.alert_card)

        main_layout.addLayout(cards_layout)

        # Data table

        table_title = QLabel("LIVE FEED DATA")
        table_title.setObjectName("sectionTitle")

        main_layout.addWidget(table_title)

        self.table = QTableWidget()

        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "Entity ID",
            "Type",
            "Route",
            "Trip ID",
            "Start Time",
            "Next Stop ID",
            "Vehicle ID"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        main_layout.addWidget(self.table)

        # Controls

        controls = QHBoxLayout()

        self.refresh_button = QPushButton("REFRESH NOW")
        self.refresh_button.clicked.connect(self.update_data)

        self.last_update = QLabel("LAST UPDATE: --")

        controls.addWidget(self.refresh_button)
        controls.addStretch()
        controls.addWidget(self.last_update)

        main_layout.addLayout(controls)

        #Communication status

        self.connection_label = QLabel("COMMUNICATION: WAITING")

        main_layout.addWidget(self.connection_label)

    def update_data(self):

        if self.worker and self.worker.isRunning():
            return

        self.refresh_button.setEnabled(False)

        self.worker = FeedSlave()

        self.worker.data_rec.connect(
            self.display_data
        )

        self.worker.error_occured.connect(
            self.display_error
        )

        self.worker.finished.connect(
            lambda: self.refresh_button.setEnabled(True)
        )

        self.worker.start()

    def display_data(self, data):

        self.system_status.setText("SYSTEM ONLINE")
        self.system_status.setStyleSheet(
            "color: #4ADE80; font-weight: bold;"
        )

        self.trip_card.set_value(data["trips"])
        self.vehicle_card.set_value(data["vehicles"])
        self.alert_card.set_value(data["alerts"])

        rows = data["rows"]

        self.table.setRowCount(len(rows))

        for idx, x in enumerate(rows):

            for cidx, cx in enumerate(x):
                item = QTableWidgetItem(str(cx))

                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

                self.table.setItem(
                    idx,
                    cidx,
                    item
                )

                current_time = datetime.now().strftime("%H:%M:%S")

                self.last_update.setText(
                    f"COMMUNICATION: OK | "
                    f"FEED VERSION: {data['version']} | "
                    f"FEED TIME: {data['feed_time']}"
                )

    def display_error(self, error):
        self.system_status.setText("CONNECTION FAILURE")

        self.system_status.setStyleSheet(
            "color: #F87171; font-weight: bold;"
        )

        self.connection_label.setText(
            f"COMMUNICATION ERROR: {error}"
        )

    def apply_styles(self):

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #17212B;
                color: #E2E8F0;
                font-family: Arial;
                font-size: 12px;
            }

            QLabel#mainTitle {
                font-size: 22px;
                font-weight: bold;
                color: #F8FAFC;
            }

            QLabel#sectionTitle {
                font-size: 15px;
                font-weight: bold;
                color: #CBD5E1;
            }

            QLabel#cardLabel {
                color: #94A3B8;
                font-size: 11px;
            }

            QLabel#systemStatus {
                color: #FBBF24;
                font-weight: bold;
            }

            QFrame#statusCard {
                background-color: #263746;
                border: 1px solid #435365;
                border-radius: 5px;
                padding: 10px;
            }

            QTableWidget {
                background-color: #202D39;
                alternate-background-color: #263746;
                gridline-color: #435365;
                border: 1px solid #435365;
                selection-background-color: #36536B;
            }

            QHeaderView::section {
                background-color: #34495E;
                color: #F8FAFC;
                padding: 8px;
                border: none;
                font-weight: bold;
            }

            QPushButton {
                background-color: #2563EB;
                color: white;
                padding: 10px 20px;
                border-radius: 4px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #3B82F6;
            }

            QPushButton:disabled {
                background-color: #475569;
            }
        """)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = HMI()
    window.show()

    sys.exit(app.exec())