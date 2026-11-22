import requests
from google.transit import gtfs_realtime_pb2

url = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-ace"

response = requests.get(url, timeout=10)
response.raise_for_status()

feed=gtfs_realtime_pb2.FeedMessage()

feed.ParseFromString(response.content)

print(feed)

"""
entity
    id: train id
    trip update
    trip
        tripid, start time, start date, route_id (A,C,E, etc)
    stoptimeupdate, the current next stop
    stopitmeupdate, following stop
    2 more stoptimeupdats, what stop it is, what time i get there
"""