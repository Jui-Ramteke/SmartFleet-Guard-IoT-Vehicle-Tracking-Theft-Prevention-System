from geopy.distance import geodesic

SAFE_ZONE = (
    19.0760,
    72.8777
)

SAFE_RADIUS = 1000


def check_geofence(
    latitude,
    longitude
):

    vehicle_location = (
        latitude,
        longitude
    )

    distance = geodesic(
        SAFE_ZONE,
        vehicle_location
    ).meters

    return (
        distance <= SAFE_RADIUS,
        distance
    )