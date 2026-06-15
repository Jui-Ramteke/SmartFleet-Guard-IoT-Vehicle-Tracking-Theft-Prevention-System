from analytics.geofence import check_geofence
from analytics.overspeed import check_overspeed


def analyze_vehicle(vehicle):

    alerts = []

    inside, distance = check_geofence(
        vehicle["latitude"],
        vehicle["longitude"]
    )

    if not inside:

        alerts.append(
            (
                "Geofence Violation",
                "HIGH"
            )
        )

    if check_overspeed(
        vehicle["speed"]
    ):

        alerts.append(
            (
                "Overspeed",
                "MEDIUM"
            )
        )

    return alerts