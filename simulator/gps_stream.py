import os
import time
import random
import pandas as pd

from datetime import datetime
from geopy.distance import geodesic

# =====================================================
# PATHS
# =====================================================

DATA_FOLDER = "data"

os.makedirs(DATA_FOLDER, exist_ok=True)

LIVE_DATA_FILE = os.path.join(
    DATA_FOLDER,
    "live_vehicle_data.csv"
)

ALERT_FILE = os.path.join(
    DATA_FOLDER,
    "alerts.csv"
)

ROUTE_FILE = os.path.join(
    DATA_FOLDER,
    "route_history.csv"
)

# =====================================================
# SECURITY SETTINGS
# =====================================================

SAFE_ZONE = (
    19.0760,
    72.8777
)

SAFE_RADIUS = 1000

OVERSPEED_LIMIT = 80

# =====================================================
# INITIALIZE FILES
# =====================================================

if not os.path.exists(ALERT_FILE):

    pd.DataFrame(
        columns=[
            "timestamp",
            "vehicle_id",
            "alert_type",
            "severity",
            "message"
        ]
    ).to_csv(ALERT_FILE, index=False)

if not os.path.exists(ROUTE_FILE):

    pd.DataFrame(
        columns=[
            "timestamp",
            "vehicle_id",
            "latitude",
            "longitude",
            "speed",
            "status"
        ]
    ).to_csv(ROUTE_FILE, index=False)

# =====================================================
# VEHICLES
# =====================================================

vehicles = [

    {
        "id": "VH001",
        "driver": "John",
        "lat": 19.0760,
        "lon": 72.8777,

        "prev_status": "Parked",

        "inside_geofence": True,
        "overspeed_active": False,
        "theft_active": False
    },

    {
        "id": "VH002",
        "driver": "Emma",
        "lat": 19.0820,
        "lon": 72.8820,

        "prev_status": "Parked",

        "inside_geofence": True,
        "overspeed_active": False,
        "theft_active": False
    },

    {
        "id": "VH003",
        "driver": "David",
        "lat": 19.0890,
        "lon": 72.8900,

        "prev_status": "Parked",

        "inside_geofence": True,
        "overspeed_active": False,
        "theft_active": False
    },

    {
        "id": "VH004",
        "driver": "Sophia",
        "lat": 19.0950,
        "lon": 72.8970,

        "prev_status": "Parked",

        "inside_geofence": True,
        "overspeed_active": False,
        "theft_active": False
    },

    {
        "id": "VH005",
        "driver": "Michael",
        "lat": 19.1020,
        "lon": 72.9030,

        "prev_status": "Parked",

        "inside_geofence": True,
        "overspeed_active": False,
        "theft_active": False
    }

]

# =====================================================
# SAVE ALERT
# =====================================================

def save_alert(
    vehicle_id,
    alert_type,
    severity,
    message
):

    alert_df = pd.DataFrame([

        {
            "timestamp": datetime.now(),
            "vehicle_id": vehicle_id,
            "alert_type": alert_type,
            "severity": severity,
            "message": message
        }

    ])

    alert_df.to_csv(
        ALERT_FILE,
        mode="a",
        header=False,
        index=False
    )

# =====================================================
# SAVE ROUTE
# =====================================================

def save_route(vehicle):

    route_df = pd.DataFrame([

        {
            "timestamp": datetime.now(),
            "vehicle_id": vehicle["id"],
            "latitude": vehicle["lat"],
            "longitude": vehicle["lon"],
            "speed": vehicle["speed"],
            "status": vehicle["status"]
        }

    ])

    route_df.to_csv(
        ROUTE_FILE,
        mode="a",
        header=False,
        index=False
    )

# =====================================================
# START
# =====================================================

print("\n🚀 SmartFleet GPS Simulator Started\n")

# =====================================================
# LOOP
# =====================================================

while True:

    updated_data = []

    for vehicle in vehicles:

        old_lat = vehicle["lat"]
        old_lon = vehicle["lon"]

        current_alert = "None"
        current_severity = "LOW"

        # =====================================
        # MOVEMENT
        # =====================================

        moving = random.choice(
            [True, False]
        )

        if moving:

            vehicle["lat"] += random.uniform(
                -0.002,
                0.002
            )

            vehicle["lon"] += random.uniform(
                -0.002,
                0.002
            )

            speed = random.randint(
                20,
                110
            )

            status = "Moving"

        else:

            speed = 0

            status = "Parked"

        vehicle["speed"] = speed
        vehicle["status"] = status

        # =====================================
        # GEOFENCE DETECTION
        # =====================================

        distance = geodesic(
            SAFE_ZONE,
            (
                vehicle["lat"],
                vehicle["lon"]
            )
        ).meters

        outside = distance > SAFE_RADIUS

        if outside and vehicle["inside_geofence"]:

            vehicle["inside_geofence"] = False

            current_alert = "Geofence Violation"
            current_severity = "HIGH"

            save_alert(
                vehicle["id"],
                current_alert,
                current_severity,
                "Vehicle left safe zone"
            )

            print(
                f"🟣 {vehicle['id']} Geofence Violation"
            )

        elif not outside:

            vehicle["inside_geofence"] = True

        # =====================================
        # OVERSPEED DETECTION
        # =====================================

        if (
            speed > OVERSPEED_LIMIT
            and
            not vehicle["overspeed_active"]
        ):

            vehicle["overspeed_active"] = True

            current_alert = "Overspeed"

            current_severity = "MEDIUM"

            save_alert(
                vehicle["id"],
                current_alert,
                current_severity,
                f"Speed reached {speed} km/h"
            )

            print(
                f"🟡 {vehicle['id']} Overspeed ({speed})"
            )

        elif speed <= OVERSPEED_LIMIT:

            vehicle["overspeed_active"] = False

        # =====================================
        # THEFT DETECTION
        # =====================================

        moved_distance = geodesic(
            (
                old_lat,
                old_lon
            ),
            (
                vehicle["lat"],
                vehicle["lon"]
            )
        ).meters

        if (
            vehicle["prev_status"] == "Parked"
            and
            moved_distance > 100
            and
            not vehicle["theft_active"]
        ):

            vehicle["theft_active"] = True

            current_alert = "Theft Alert"

            current_severity = "CRITICAL"

            save_alert(
                vehicle["id"],
                current_alert,
                current_severity,
                "Unauthorized movement detected"
            )

            print(
                f"🔴 {vehicle['id']} Theft Alert"
            )

        elif status == "Parked":

            vehicle["theft_active"] = False

        vehicle["prev_status"] = status

        # =====================================
        # ROUTE LOG
        # =====================================

        save_route(vehicle)

        # =====================================
        # LIVE DATA
        # =====================================

        updated_data.append({

            "timestamp": datetime.now(),

            "vehicle_id": vehicle["id"],

            "driver": vehicle["driver"],

            "latitude": vehicle["lat"],

            "longitude": vehicle["lon"],

            "speed": speed,

            "status": status,

            "alert": current_alert,

            "severity": current_severity
        })

    # =====================================
    # UPDATE LIVE DATA
    # =====================================

    live_df = pd.DataFrame(
        updated_data
    )

    live_df.to_csv(
        LIVE_DATA_FILE,
        index=False
    )

    print(
        f"✅ GPS Updated | {datetime.now().strftime('%H:%M:%S')}"
    )

    time.sleep(2)