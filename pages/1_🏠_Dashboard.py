import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Dashboard",
    page_icon="🚗",
    layout="wide"
)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

try:
    df = pd.read_csv("data/live_vehicle_data.csv")
except:
    st.error("No live vehicle data available.")
    st.stop()

# ---------------------------------------------------
# KPI CALCULATIONS
# ---------------------------------------------------

total_vehicles = len(df)

active_vehicles = len(
    df[df["status"] == "Moving"]
)

parked_vehicles = len(
    df[df["status"] == "Parked"]
)

avg_speed = round(
    df["speed"].mean(),
    1
)

fleet_health = round(
    (active_vehicles / total_vehicles) * 100,
    0
)

# Dummy values for now
critical_alerts = 0
security_score = 92

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

.stApp{
    background:#070B14;
}


.purple-card{
    background:linear-gradient(
    135deg,
    #7C3AED,
    #A855F7
    );

    padding:20px;
    border-radius:20px;
}

.green-card{
    background:linear-gradient(
    135deg,
    #16A34A,
    #22C55E
    );

    padding:20px;
    border-radius:20px;
}

.yellow-card{
    background:linear-gradient(
    135deg,
    #CA8A04,
    #FACC15
    );

    padding:20px;
    border-radius:20px;
}

.blue-card{
    background:linear-gradient(
    135deg,
    #2563EB,
    #38BDF8
    );

    padding:20px;
    border-radius:20px;
}

.pink-card{
    background:linear-gradient(
    135deg,
    #DB2777,
    #EC4899
    );

    padding:20px;
    border-radius:20px;
}
                        
.hero{
    background:linear-gradient(
        135deg,
        #7c3aed,
        #ec4899
    );
    
    padding:35px;
    
    border-radius:25px;
    
    margin-bottom:25px;
    
    box-shadow:
    0 0 30px rgba(
        168,85,247,0.4
    );
}

.hero h1{
    color:white;
    margin:0;
    font-size:46px;
}

.hero p{
    color:white;
    opacity:0.9;
    margin-top:10px;
}

.card{
    background:#121826;
    
    padding:20px;
    
    border-radius:18px;
    
    border:1px solid rgba(
        255,255,255,0.05
    );
    
    box-shadow:
    0 0 15px rgba(
        168,85,247,0.15
    );
    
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
    margin-bottom:15px;
}

.alert-box{
    background:#121826;
    
    padding:15px;
    
    border-radius:12px;
    
    margin-bottom:10px;
    
    color:white;
}

.quick-btn{
    background:#121826;
    
    padding:20px;
    
    border-radius:15px;
    
    text-align:center;
    
    color:white;
    
    border:1px solid rgba(
        255,255,255,0.05
    );
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HERO
# ---------------------------------------------------

st.markdown("""
<div class="hero">
<h1>🚗 SmartFleet Guard</h1>
<p>
Enterprise IoT Vehicle Tracking &
Theft Prevention Platform
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# KPI ROW
# ---------------------------------------------------

c1,c2,c3,c4,c5 = st.columns(5)

with c1:
    st.markdown(f"""
    <div class="card">
    <div class="metric-title">
    Total Vehicles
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
    Active Fleet
    </div>
    <div class="metric-value">
    {active_vehicles}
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
    {parked_vehicles}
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

with c5:
    st.markdown(f"""
    <div class="card">
    <div class="metric-title">
    Fleet Health
    </div>
    <div class="metric-value">
    {fleet_health}%
    </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# MAIN OVERVIEW
# ---------------------------------------------------

left,right = st.columns([2,1])

# ---------------------------------------------------
# MINI FLEET MAP PREVIEW
# ---------------------------------------------------

with left:

    st.markdown(
        "<div class='section'>🗺 Fleet Overview</div>",
        unsafe_allow_html=True
    )

    st.info(
        "Fleet Map preview will appear here after Fleet Map module is built."
    )

    st.dataframe(
        df[
            [
                "vehicle_id",
                "driver",
                "status",
                "speed"
            ]
        ],
        use_container_width=True,
        height=220
    )

# ---------------------------------------------------
# SECURITY OVERVIEW
# ---------------------------------------------------

with right:

    st.markdown(
        "<div class='section'>🔒 Security</div>",
        unsafe_allow_html=True
    )

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=security_score,
            title={
                "text":"Security Score"
            },
            gauge={
                "axis":{
                    "range":[0,100]
                },
                "bar":{
                    "color":"#A855F7"
                }
            }
        )
    )

    gauge.update_layout(
        height=250,
        paper_bgcolor="#121826",
        font_color="white"
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

    st.success("🟢 Fleet Secure")

# ---------------------------------------------------
# RECENT ALERTS
# ---------------------------------------------------

st.markdown(
    "<div class='section'>🚨 Recent Alerts</div>",
    unsafe_allow_html=True
)

alerts = [
    "VH002 entered monitoring mode",
    "VH004 operating normally",
    "No theft events detected",
    "All geofence zones secure"
]

for alert in alerts:

    st.markdown(
        f"""
        <div class='alert-box'>
        {alert}
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------------------------------------------------
# QUICK ACTIONS
# ---------------------------------------------------

st.markdown(
    "<div class='section'>⚡ Quick Actions</div>",
    unsafe_allow_html=True
)

q1,q2,q3 = st.columns(3)

with q1:
    st.info("🗺 Open Fleet Map")

with q2:
    st.warning("🔒 Open Security Center")

with q3:
    st.success("📄 Generate Fleet Report")

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("---")

st.caption(
    "SmartFleet Guard • Enterprise IoT Fleet Monitoring Platform"
)