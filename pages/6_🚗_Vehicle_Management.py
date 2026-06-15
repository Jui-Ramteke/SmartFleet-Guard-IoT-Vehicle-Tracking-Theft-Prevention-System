import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Vehicle Management",
    page_icon="🚗",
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
        #16A34A,
        #22C55E
    );

    padding:30px;
    border-radius:20px;
    margin-bottom:20px;

    box-shadow:
    0 0 25px rgba(
        34,197,94,0.4
    );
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
    color:white;
}

.metric{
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
# LOAD DATA
# =====================================================

try:

    vehicles_df = pd.read_csv(
        "data/live_vehicle_data.csv"
    )

except:

    st.error(
        "live_vehicle_data.csv not found"
    )

    st.stop()

try:

    alerts_df = pd.read_csv(
        "data/alerts.csv"
    )

except:

    alerts_df = pd.DataFrame()

try:

    routes_df = pd.read_csv(
        "data/route_history.csv"
    )

except:

    routes_df = pd.DataFrame()

# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">

<h1>🚗 Vehicle Management Center</h1>

<p>
Live Vehicle Monitoring & Fleet Operations
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# VEHICLE SELECTOR
# =====================================================

vehicle_ids = vehicles_df[
    "vehicle_id"
].tolist()

selected_vehicle = st.selectbox(
    "Select Vehicle",
    vehicle_ids
)

vehicle = vehicles_df[
    vehicles_df["vehicle_id"]
    == selected_vehicle
].iloc[0]

# =====================================================
# INFO CARDS
# =====================================================

c1,c2,c3,c4 = st.columns(4)

with c1:

    st.markdown(f"""
    <div class="card">

    <h4>Vehicle ID</h4>

    <div class="metric">
    {vehicle["vehicle_id"]}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c2:

    st.markdown(f"""
    <div class="card">

    <h4>Driver</h4>

    <div class="metric">
    {vehicle["driver"]}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c3:

    st.markdown(f"""
    <div class="card">

    <h4>Speed</h4>

    <div class="metric">
    {vehicle["speed"]} km/h
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c4:

    st.markdown(f"""
    <div class="card">

    <h4>Status</h4>

    <div class="metric">
    {vehicle["status"]}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

# =====================================================
# GOOGLE MAPS
# =====================================================

st.markdown(
    "<div class='section'>📍 Location</div>",
    unsafe_allow_html=True
)

lat = vehicle["latitude"]
lon = vehicle["longitude"]

google_maps_url = (
    f"https://www.google.com/maps?q="
    f"{lat},{lon}"
)

st.link_button(
    "Open In Google Maps",
    google_maps_url
)

# =====================================================
# SECURITY STATUS
# =====================================================

st.markdown(
    "<div class='section'>🛡 Security Status</div>",
    unsafe_allow_html=True
)

latest_alert = "No Alerts"

if not alerts_df.empty:

    vehicle_alerts = alerts_df[
        alerts_df["vehicle_id"]
        == selected_vehicle
    ]

    if not vehicle_alerts.empty:

        latest_alert = (
            vehicle_alerts.iloc[-1]
            ["alert_type"]
        )

st.success(
    f"Latest Security Event: {latest_alert}"
)

# =====================================================
# IMMOBILIZATION
# =====================================================

st.markdown(
    "<div class='section'>⛔ Vehicle Immobilization</div>",
    unsafe_allow_html=True
)

if st.button(
    "Simulate Immobilize Vehicle"
):

    st.error(
        f"{selected_vehicle} Immobilized"
    )

# =====================================================
# ROUTE HISTORY
# =====================================================

if not routes_df.empty:

    st.markdown(
        "<div class='section'>🛣 Route History</div>",
        unsafe_allow_html=True
    )

    vehicle_routes = routes_df[
        routes_df["vehicle_id"]
        == selected_vehicle
    ]

    st.dataframe(
        vehicle_routes.tail(100),
        use_container_width=True
    )

# =====================================================
# SPEED TREND
# =====================================================

if not routes_df.empty:

    vehicle_routes = routes_df[
        routes_df["vehicle_id"]
        == selected_vehicle
    ]

    if not vehicle_routes.empty:

        chart = px.line(
            vehicle_routes.tail(50),
            y="speed",
            title="Speed Trend"
        )

        chart.update_layout(
            paper_bgcolor="#121826",
            plot_bgcolor="#121826",
            font_color="white"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "SmartFleet Guard • Vehicle Operations Center"
)