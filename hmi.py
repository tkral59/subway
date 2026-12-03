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
        self.time.timeout.connect(self.update_data)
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

        