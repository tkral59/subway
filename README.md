# Goals
- Learn api endpoint communcation
- Learn HMI/GUI creation
- eventually create pcb emulating realtime train locations

# Entity object fed from api endpoint

entity
    id: train id
    trip update
    trip
        tripid, start time, start date, route_id (A,C,E, etc)
    stoptimeupdate, the current next stop
    stopitmeupdate, following stop
    2 more stoptimeupdats, what stop it is, what time i get there
