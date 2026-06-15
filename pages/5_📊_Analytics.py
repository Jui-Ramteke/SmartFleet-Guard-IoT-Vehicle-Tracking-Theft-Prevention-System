import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Fleet Analytics",
    page_icon="📊",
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
        #06B6D4,
        #3B82F6
    );

    padding:30px;
    border-radius:20px;
    margin-bottom:20px;

    box-shadow:
    0 0 25px rgba(
        59,130,246,0.4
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
    font-size:14px;
}

.metric-value{
    color:white;
    font-size:32px;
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

<h1>📊 Fleet Analytics Center</h1>

<p>
Advanced Analytics, Performance Metrics &
Fleet Intelligence Dashboard
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# KPIs
# =====================================================

total_vehicles = len(vehicles_df)

moving_vehicles = len(
    vehicles_df[
        vehicles_df["status"] == "Moving"
    ]
)

avg_speed = round(
    vehicles_df["speed"].mean(),
    1
)

total_alerts = len(alerts_df)

c1,c2,c3,c4 = st.columns(4)

with c1:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Fleet Size
    </div>

    <div class="metric-value">
    {total_vehicles}
    </div>

    </div>
    """, unsafe_allow_html=True)

with c2:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Moving Vehicles
    </div>

    <div class="metric-value">
    {moving_vehicles}
    </div>

    </div>
    """, unsafe_allow_html=True)

with c3:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Average Speed
    </div>

    <div class="metric-value">
    {avg_speed}
    </div>

    </div>
    """, unsafe_allow_html=True)

with c4:

    st.markdown(f"""
    <div class="card">

    <div class="metric-title">
    Security Alerts
    </div>

    <div class="metric-value">
    {total_alerts}
    </div>

    </div>
    """, unsafe_allow_html=True)

# =====================================================
# SPEED ANALYTICS
# =====================================================

st.markdown(
    "<div class='section'>🚗 Fleet Speed Analytics</div>",
    unsafe_allow_html=True
)

left,right = st.columns(2)

with left:

    speed_chart = px.bar(
        vehicles_df,
        x="vehicle_id",
        y="speed",
        color="speed",
        title="Vehicle Speeds"
    )

    speed_chart.update_layout(
        paper_bgcolor="#121826",
        plot_bgcolor="#121826",
        font_color="white"
    )

    st.plotly_chart(
        speed_chart,
        use_container_width=True
    )

with right:

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=avg_speed,

            gauge={
                "axis":{
                    "range":[0,120]
                },

                "bar":{
                    "color":"#06B6D4"
                }
            }
        )
    )

    gauge.update_layout(
        paper_bgcolor="#121826",
        font_color="white",
        height=420
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

# =====================================================
# VEHICLE STATUS
# =====================================================

st.markdown(
    "<div class='section'>🚦 Vehicle Status Distribution</div>",
    unsafe_allow_html=True
)

status_chart = px.pie(
    vehicles_df,
    names="status",
    hole=0.65
)

status_chart.update_layout(
    paper_bgcolor="#121826",
    font_color="white"
)

st.plotly_chart(
    status_chart,
    use_container_width=True
)

# =====================================================
# ALERT ANALYTICS
# =====================================================

if not alerts_df.empty:

    st.markdown(
        "<div class='section'>🚨 Security Analytics</div>",
        unsafe_allow_html=True
    )

    alert_chart = px.histogram(
        alerts_df,
        x="alert_type",
        color="severity"
    )

    alert_chart.update_layout(
        paper_bgcolor="#121826",
        plot_bgcolor="#121826",
        font_color="white"
    )

    st.plotly_chart(
        alert_chart,
        use_container_width=True
    )

# =====================================================
# LEADERBOARD
# =====================================================

st.markdown(
    "<div class='section'>🏆 Vehicle Leaderboard</div>",
    unsafe_allow_html=True
)

leaderboard = vehicles_df[
    [
        "vehicle_id",
        "driver",
        "speed",
        "status"
    ]
].sort_values(
    by="speed",
    ascending=False
)

st.dataframe(
    leaderboard,
    use_container_width=True,
    height=250
)

# =====================================================
# ROUTE ANALYTICS
# =====================================================

if not routes_df.empty:

    st.markdown(
        "<div class='section'>🛣 Route History Analytics</div>",
        unsafe_allow_html=True
    )

    route_counts = (
        routes_df.groupby(
            "vehicle_id"
        )
        .size()
        .reset_index(
            name="records"
        )
    )

    route_chart = px.bar(
        route_counts,
        x="vehicle_id",
        y="records",
        color="records"
    )

    route_chart.update_layout(
        paper_bgcolor="#121826",
        plot_bgcolor="#121826",
        font_color="white"
    )

    st.plotly_chart(
        route_chart,
        use_container_width=True
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "SmartFleet Guard • Fleet Analytics Center"
)