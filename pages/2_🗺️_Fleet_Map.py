import streamlit as st
import pandas as pd
import folium

from streamlit_folium import st_folium

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Fleet Map",
    page_icon="🗺️",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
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
        #38BDF8
    );

    padding:30px;

    border-radius:20px;

    margin-bottom:20px;

    box-shadow:
    0 0 25px rgba(
        56,189,248,0.4
    );
}

.hero h1{
    color:white;
    margin:0;
}

.hero p{
    color:white;
    opacity:0.9;
}

.card{

    background:#121826;

    padding:20px;

    border-radius:20px;

    text-align:center;

    border:1px solid rgba(
        255,255,255,0.05
    );

    box-shadow:
    0 0 15px rgba(
        56,189,248,0.15
    );
}

.metric-title{
    color:#94A3B8;
    font-size:14px;
}

.metric-value{
    color:white;
    font-size:30px;
    font-weight:bold;
}

.section{
    color:white;
    font-size:24px;
    font-weight:700;
    margin-top:20px;
    margin-bottom:10px;
}

.vehicle-card{

    background:#121826;

    padding:15px;

    border-radius:15px;

    margin-bottom:10px;

    border-left:4px solid #38BDF8;

    color:white;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD DATA
# =====================================================

try:

    df = pd.read_csv(
        "data/live_vehicle_data.csv"
    )

except:

    st.error(
        "No live vehicle data available."
    )

    st.stop()

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">

<h1>🗺️ Fleet Map Center</h1>

<p>
Real-Time Vehicle Tracking & Fleet Monitoring
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# KPI SECTION
# =====================================================

total = len(df)

moving = len(
    df[df["status"] == "Moving"]
)

parked = len(
    df[df["status"] == "Parked"]
)

avg_speed = round(
    df["speed"].mean(),
    1
)

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="card">
    <div class="metric-title">
    Total Vehicles
    </div>

    <div class="metric-value">
    {total}
    </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="card">
    <div class="metric-title">
    Moving
    </div>

    <div class="metric-value">
    {moving}
    </div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="card">
    <div class="metric-title">
    Parked
    </div>

    <div class="metric-value">
    {parked}
    </div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="card">
    <div class="metric-title">
    Avg Speed
    </div>

    <div class="metric-value">
    {avg_speed}
    </div>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# MAP + SIDEBAR PANEL
# =====================================================

left,right = st.columns([3,1])

# =====================================================
# LIVE MAP
# =====================================================


with left:

    st.markdown(
        "<div class='section'>🌍 Live Fleet Map</div>",
        unsafe_allow_html=True
    )

    center = [
        df["latitude"].mean(),
        df["longitude"].mean()
    ]

    fleet_map = folium.Map(
        location=center,
        zoom_start=13,
        tiles="CartoDB dark_matter"
    )

    for _, vehicle in df.iterrows():

        if vehicle["status"] == "Moving":

            marker_color = "green"

        else:

            marker_color = "orange"

        popup = f"""
        <b>Vehicle:</b> {vehicle['vehicle_id']}<br>
        <b>Driver:</b> {vehicle['driver']}<br>
        <b>Speed:</b> {vehicle['speed']} km/h<br>
        <b>Status:</b> {vehicle['status']}
        """

        folium.Marker(

            location=[
                vehicle["latitude"],
                vehicle["longitude"]
            ],

            popup=popup,

            tooltip=vehicle["vehicle_id"],

            icon=folium.Icon(
                color=marker_color,
                icon="car",
                prefix="fa"
            )

        ).add_to(fleet_map)

    st_folium(
        fleet_map,
        height=650,
        width=None
    )

# =====================================================
# VEHICLE CONTROL PANEL
# =====================================================

with right:

    st.markdown(
        "<div class='section'>🚗 Vehicle Search</div>",
        unsafe_allow_html=True
    )

    selected_vehicle = st.selectbox(
        "Select Vehicle",
        df["vehicle_id"]
    )

    vehicle_data = df[
        df["vehicle_id"]
        ==
        selected_vehicle
    ]

    row = vehicle_data.iloc[0]

    st.markdown(f"""
    <div class="vehicle-card">

    <h4>{row['vehicle_id']}</h4>

    Driver: {row['driver']}<br>

    Status: {row['status']}<br>

    Speed: {row['speed']} km/h

    </div>
    """, unsafe_allow_html=True)

    lat = float(row["latitude"])
    lon = float(row["longitude"])

    google_maps = (
        f"https://www.google.com/maps?q="
        f"{lat},{lon}"
    )

    st.link_button(
        "📍 Open In Google Maps",
        google_maps
    )

    st.markdown("---")

    st.markdown(
        "<div class='section'>📋 Vehicle Details</div>",
        unsafe_allow_html=True
    )

    st.dataframe(
        vehicle_data,
        use_container_width=True
    )

# =====================================================
# FLEET STATUS
# =====================================================

st.markdown(
    "<div class='section'>🚘 Fleet Status Overview</div>",
    unsafe_allow_html=True
)

cols = st.columns(len(df))

for idx, (_, vehicle) in enumerate(df.iterrows()):

    with cols[idx]:

        if vehicle["status"] == "Moving":

            color = "#22C55E"

        else:

            color = "#FACC15"

        st.markdown(f"""
        <div style="
        background:#121826;
        padding:15px;
        border-radius:15px;
        text-align:center;
        border-top:4px solid {color};
        color:white;
        ">

        <h4>{vehicle['vehicle_id']}</h4>

        {vehicle['driver']}<br>

        {vehicle['status']}<br>

        {vehicle['speed']} km/h

        </div>
        """, unsafe_allow_html=True)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "SmartFleet Guard • Fleet Tracking & Location Intelligence Center"
)