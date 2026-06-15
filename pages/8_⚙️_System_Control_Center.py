import streamlit as st
import pandas as pd
import os
from datetime import datetime

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="System Control Center",
    page_icon="⚙️",
    layout="wide"
)

# =====================================================
# CSS
# =====================================================

st.markdown("""
<style>

.stApp{
    background:#070B14;
}

.hero{
    background:linear-gradient(
        135deg,
        #2563EB,
        #7C3AED
    );

    padding:30px;
    border-radius:20px;
    margin-bottom:20px;
}

.hero h1{
    color:white;
    margin:0;
}

.hero p{
    color:white;
}

.card{
    background:#121826;
    padding:20px;
    border-radius:20px;
    text-align:center;
}

.metric-title{
    color:#94A3B8;
}

.metric-value{
    color:white;
    font-size:28px;
    font-weight:bold;
}

.section{
    color:white;
    font-size:24px;
    font-weight:700;
    margin-top:20px;
    margin-bottom:10px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">

<h1>⚙️ Fleet System Control Center</h1>

<p>
IoT Command & Control Platform
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# FILES
# =====================================================

ALERT_FILE = "data/alerts.csv"
ROUTE_FILE = "data/route_history.csv"
LIVE_FILE = "data/live_vehicle_data.csv"

# =====================================================
# SYSTEM HEALTH
# =====================================================

st.markdown(
    "<div class='section'>🖥 System Health</div>",
    unsafe_allow_html=True
)

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric(
        "GPS Simulator",
        "ONLINE"
    )

with c2:
    st.metric(
        "Geofence Engine",
        "ACTIVE"
    )

with c3:
    st.metric(
        "Theft Detection",
        "ACTIVE"
    )

with c4:
    st.metric(
        "Alert Engine",
        "ACTIVE"
    )

# =====================================================
# SYSTEM STATS
# =====================================================

alerts_count = 0
routes_count = 0
vehicle_count = 0

if os.path.exists(ALERT_FILE):
    alerts_count = len(
        pd.read_csv(ALERT_FILE)
    )

if os.path.exists(ROUTE_FILE):
    routes_count = len(
        pd.read_csv(ROUTE_FILE)
    )

if os.path.exists(LIVE_FILE):
    vehicle_count = len(
        pd.read_csv(LIVE_FILE)
    )

st.markdown(
    "<div class='section'>📊 System Statistics</div>",
    unsafe_allow_html=True
)

c1,c2,c3 = st.columns(3)

with c1:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Total Alerts
    </div>

    <div class="metric-value">
    {alerts_count}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c2:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Route Records
    </div>

    <div class="metric-value">
    {routes_count}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c3:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Vehicles
    </div>

    <div class="metric-value">
    {vehicle_count}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

# =====================================================
# CONTROL PANEL
# =====================================================

st.markdown(
    "<div class='section'>🎛 Control Panel</div>",
    unsafe_allow_html=True
)

left,right = st.columns(2)

# =====================================================
# RESET ALERTS
# =====================================================

with left:

    if st.button(
        "🗑 Reset Alerts",
        use_container_width=True
    ):

        pd.DataFrame(
            columns=[
                "timestamp",
                "vehicle_id",
                "alert_type",
                "severity",
                "message"
            ]
        ).to_csv(
            ALERT_FILE,
            index=False
        )

        st.success(
            "Alerts Reset Successfully"
        )

# =====================================================
# RESET ROUTES
# =====================================================

with right:

    if st.button(
        "🛣 Reset Route History",
        use_container_width=True
    ):

        pd.DataFrame(
            columns=[
                "timestamp",
                "vehicle_id",
                "latitude",
                "longitude",
                "speed",
                "status"
            ]
        ).to_csv(
            ROUTE_FILE,
            index=False
        )

        st.success(
            "Route History Cleared"
        )

# =====================================================
# EMERGENCY LOCKDOWN
# =====================================================

st.markdown(
    "<div class='section'>🚨 Emergency Controls</div>",
    unsafe_allow_html=True
)

if st.button(
    "🔒 Emergency Fleet Lockdown",
    use_container_width=True
):

    st.error(
        "Fleet Lockdown Activated (Simulation)"
    )

# =====================================================
# IMMOBILIZATION PANEL
# =====================================================

st.markdown(
    "<div class='section'>⛔ Vehicle Immobilization</div>",
    unsafe_allow_html=True
)

if os.path.exists(LIVE_FILE):

    vehicles = pd.read_csv(
        LIVE_FILE
    )

    if not vehicles.empty:

        vehicle_id = st.selectbox(
            "Select Vehicle",
            vehicles["vehicle_id"]
        )

        if st.button(
            "Immobilize Vehicle",
            use_container_width=True
        ):

            st.warning(
                f"{vehicle_id} Immobilized"
            )

# =====================================================
# SYSTEM CONFIGURATION
# =====================================================

st.markdown(
    "<div class='section'>⚡ Detection Engines</div>",
    unsafe_allow_html=True
)

geofence = st.toggle(
    "Geofence Detection",
    value=True
)

theft = st.toggle(
    "Theft Detection",
    value=True
)

overspeed = st.toggle(
    "Overspeed Detection",
    value=True
)

st.success(
    f"""
    Geofence: {geofence}
    | Theft: {theft}
    | Overspeed: {overspeed}
    """
)

# =====================================================
# SYSTEM LOG
# =====================================================

st.markdown(
    "<div class='section'>📜 System Log</div>",
    unsafe_allow_html=True
)

st.code(
f"""
[{datetime.now()}]

System Status : ONLINE
GPS Simulator : ACTIVE
Fleet Monitor : ACTIVE
Security Engine : ACTIVE
"""
)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "SmartFleet Guard • Command & Control Center"
)