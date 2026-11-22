import sys
import requests

from PySide6.QtCore import QThread, QTimer, Signal, Qt

FEED_URL = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs"
URL_EXTNS = [
    "ace",
    "bdfm",
    "g",
    "jz",
    "nqrw",
    "l",
    "", #ALL NUMBER LINES AND S
    "si" #SIR
]

REFRESH_INTERVAL = 15000

class FeedSlave(QThread):
    data_rec = Signal(object)
    error = Signal(str)

    def run(self):

            try:
                response = requests.get(
                     FEED_URL,
                     timeout=10
                )

                reponse.raise_for_status()
