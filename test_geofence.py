from analytics.geofence import check_geofence

inside, distance = check_geofence(
    19.0825,
    72.8870
)

print(inside)
print(distance)