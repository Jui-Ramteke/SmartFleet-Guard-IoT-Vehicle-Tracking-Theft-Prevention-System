from geopy.distance import geodesic


def detect_theft(
    old_lat,
    old_lon,
    new_lat,
    new_lon,
    previous_status
):

    distance = geodesic(
        (
            old_lat,
            old_lon
        ),
        (
            new_lat,
            new_lon
        )
    ).meters

    if (
        previous_status == "Parked"
        and
        distance > 50
    ):

        return True

    return False