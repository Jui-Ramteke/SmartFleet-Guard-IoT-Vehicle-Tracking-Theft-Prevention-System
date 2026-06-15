import csv
import os
from datetime import datetime

FILE_PATH = "data/route_history.csv"


def initialize_routes():

    if not os.path.exists(FILE_PATH):

        with open(
            FILE_PATH,
            "w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "timestamp",
                "vehicle_id",
                "latitude",
                "longitude",
                "speed",
                "status"
            ])


def save_route(vehicle):

    with open(
        FILE_PATH,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            vehicle["vehicle_id"],
            vehicle["latitude"],
            vehicle["longitude"],
            vehicle["speed"],
            vehicle["status"]
        ])