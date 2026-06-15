import csv
import os
from datetime import datetime

FILE_PATH = "data/vehicle_history.csv"


def initialize_csv():

    if not os.path.exists(FILE_PATH):

        with open(FILE_PATH, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(
                [
                    "timestamp",
                    "vehicle_id",
                    "driver",
                    "latitude",
                    "longitude",
                    "speed",
                    "status",
                    "alert"
                ]
            )


def log_vehicle_data(vehicle):

    with open(FILE_PATH, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                datetime.now(),
                vehicle["id"],
                vehicle["driver"],
                vehicle["lat"],
                vehicle["lon"],
                vehicle["speed"],
                vehicle["status"],
                vehicle["alert"]
            ]
        )