import random

vehicles = [
    {
        "id": "VH001",
        "driver": "John",
        "lat": 19.0760,
        "lon": 72.8777,
        "speed": 0,
        "status": "Parked",
        "alert": "None"
    },
    {
        "id": "VH002",
        "driver": "Emma",
        "lat": 19.0820,
        "lon": 72.8820,
        "speed": 0,
        "status": "Parked",
        "alert": "None"
    },
    {
        "id": "VH003",
        "driver": "David",
        "lat": 19.0890,
        "lon": 72.8900,
        "speed": 0,
        "status": "Parked",
        "alert": "None"
    },
    {
        "id": "VH004",
        "driver": "Sophia",
        "lat": 19.0950,
        "lon": 72.8970,
        "speed": 0,
        "status": "Parked",
        "alert": "None"
    },
    {
        "id": "VH005",
        "driver": "Michael",
        "lat": 19.1020,
        "lon": 72.9030,
        "speed": 0,
        "status": "Parked",
        "alert": "None"
    }
]


def update_vehicle_positions():

    for vehicle in vehicles:

        moving = random.choice([True, False])

        if moving:

            vehicle["lat"] += random.uniform(-0.001, 0.001)

            vehicle["lon"] += random.uniform(-0.001, 0.001)

            vehicle["speed"] = random.randint(20, 100)

            vehicle["status"] = "Moving"

        else:

            vehicle["speed"] = 0

            vehicle["status"] = "Parked"

    return vehicles