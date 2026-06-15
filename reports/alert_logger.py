import csv
import os
from datetime import datetime

FILE_PATH = "data/alerts.csv"


def initialize_alert_file():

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
                "alert_type",
                "severity",
                "message"
            ])


def save_alert(
    vehicle_id,
    alert_type,
    severity,
    message
):

    with open(
        FILE_PATH,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            vehicle_id,
            alert_type,
            severity,
            message
        ])