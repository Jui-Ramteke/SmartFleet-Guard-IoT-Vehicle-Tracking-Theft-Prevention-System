import streamlit as st
import pandas as pd

from datetime import datetime

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Reports Center",
    page_icon="📄",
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
        #F59E0B,
        #EF4444
    );

    padding:30px;
    border-radius:20px;
    margin-bottom:20px;

    box-shadow:
    0 0 25px rgba(
        245,158,11,0.4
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
    text-align:center;
}

.metric-title{
    color:#94A3B8;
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
    vehicles_df = pd.DataFrame()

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

<h1>📄 Fleet Reports Center</h1>

<p>
Generate Executive Reports, Alert Reports
and Fleet Performance Reports
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# KPIs
# =====================================================

fleet_size = len(vehicles_df)

moving = 0

if not vehicles_df.empty:

    moving = len(
        vehicles_df[
            vehicles_df["status"] == "Moving"
        ]
    )

total_alerts = len(alerts_df)

route_records = len(routes_df)

c1,c2,c3,c4 = st.columns(4)

with c1:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Fleet Size
    </div>

    <div class="metric-value">
    {fleet_size}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c2:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Active Vehicles
    </div>

    <div class="metric-value">
    {moving}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c3:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Alerts
    </div>

    <div class="metric-value">
    {total_alerts}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

with c4:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Route Records
    </div>

    <div class="metric-value">
    {route_records}
    </div>

    </div>
    """,
    unsafe_allow_html=True)

# =====================================================
# REPORT TYPE
# =====================================================

st.markdown(
    "<div class='section'>📊 Generate Reports</div>",
    unsafe_allow_html=True
)

report_type = st.selectbox(
    "Select Report",
    [
        "Fleet Summary",
        "Vehicle Report",
        "Alert Report",
        "Route History"
    ]
)

# =====================================================
# REPORT DATA
# =====================================================

if report_type == "Fleet Summary":

    report_df = vehicles_df

elif report_type == "Vehicle Report":

    report_df = vehicles_df

elif report_type == "Alert Report":

    report_df = alerts_df

else:

    report_df = routes_df

# =====================================================
# REPORT PREVIEW
# =====================================================

st.markdown(
    "<div class='section'>👁 Report Preview</div>",
    unsafe_allow_html=True
)

st.dataframe(
    report_df,
    use_container_width=True,
    height=400
)

# =====================================================
# CSV DOWNLOAD
# =====================================================

st.markdown(
    "<div class='section'>⬇ Export CSV</div>",
    unsafe_allow_html=True
)

csv = report_df.to_csv(
    index=False
)

st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name=f"{report_type}.csv",
    mime="text/csv"
)

# =====================================================
# EXECUTIVE SUMMARY
# =====================================================

st.markdown(
    "<div class='section'>📋 Executive Summary</div>",
    unsafe_allow_html=True
)

summary = f"""
Fleet Report Generated

Generated On:
{datetime.now()}

Fleet Size:
{fleet_size}

Active Vehicles:
{moving}

Total Alerts:
{total_alerts}

Route Records:
{route_records}
"""

st.text_area(
    "Summary",
    summary,
    height=250
)

# =====================================================
# DOWNLOAD SUMMARY
# =====================================================

st.download_button(
    label="Download Executive Summary",
    data=summary,
    file_name="Executive_Summary.txt"
)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "SmartFleet Guard • Reports Center"
)