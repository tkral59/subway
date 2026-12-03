import sys
import requests

from PySide6.QtCore import QThread, QTimer, Signal, Qt
from google.transit import gtfs_realtime_pb2
from datetime import datetime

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

                response.raise_for_status()

                feed = gtfs_realtime_pb2.FeedMessage()
                feed.ParseFromString(response.content)

                rows=[]

                trips = 0
                cars = 0
                alerts = 0

                for entity in feed.entity:

                    record_type = "Unkown"
                    route = "" 
                    trip_id = "" 
                    start_time = ""
                    stop_id = ""
                    vehicle_id = ""

                    if entity.HasField("trip_update"):

                        trips += 1
                        record_type = "Trip Update"

                        trip = entity.trip_update.trip
                        route = trip.route_id
                        trip_id = trip.trip_id
                        start_time = trip.start_time

                        if entity.trip_update.stop_time_update:
                            stop_id=(
                                entity.trip_update.stop_time_update[0].stop_id
                            )

                    elif entity.HasField("vehicle"):

                        cars += 1
                        record_type = "Vehicle"

                        vehicle = entity.vehicle

                        route = vehicle.trip.route_id
                        trip_id = vehicle.trip.trip_id
                        vehicle_id = vehicle.vehicle.id

                    elif entity.HasField("alert"):

                        alerts += 1
                        record_type = "Alert"

                        rows.append([
                            entity.id,
                            record_type,
                            route,
                            trip_id,
                            start_time,
                            stop_id,
                            vehicle_id
                        ])

                    timestamp = feed.header.timestamp

                    if timestamp:
                        feed_time = datetime.fromtimestamp(
                            timestamp
                        ).strftime("%H:%M:%S")
                    else:
                        feed_time = "Unavailable"

                    result = {
                        "rows": rows,
                        "trips": trips,
                        "vehicles": cars,
                        "alerts": alerts,
                        "feed_time": feed_time,
                        "version": feed.header.gtfs_realtime_version
                    }

                    self.data_received.emit(result)

            except Exception as error:
                self.error_occured.emit(str(error))
