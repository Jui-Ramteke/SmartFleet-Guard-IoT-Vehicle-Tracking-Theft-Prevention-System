import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Security Center",
    page_icon="🔒",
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
        #581C87,
        #A855F7
    );

    padding:30px;
    border-radius:20px;
    margin-bottom:20px;

    box-shadow:
    0 0 25px rgba(
        168,85,247,0.5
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
    border:1px solid rgba(
        255,255,255,0.05
    );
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
    margin-top:15px;
    margin-bottom:10px;
}

.threat-low{
    background:#14532D;
    color:white;
    padding:20px;
    border-radius:15px;
}

.threat-medium{
    background:#78350F;
    color:white;
    padding:20px;
    border-radius:15px;
}

.threat-high{
    background:#7F1D1D;
    color:white;
    padding:20px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD DATA
# =====================================================

try:
    alerts_df = pd.read_csv(
        "data/alerts.csv"
    )
except:
    st.error("alerts.csv not found")
    st.stop()

try:
    vehicles_df = pd.read_csv(
        "data/live_vehicle_data.csv"
    )
except:
    st.error("live_vehicle_data.csv not found")
    st.stop()

# =====================================================
# FIX MESSAGE COLUMN
# =====================================================

if "message" not in alerts_df.columns:

    alerts_df["message"] = (
        alerts_df["alert_type"]
        .astype(str)
        + " detected"
    )

# =====================================================
# METRICS
# =====================================================

total_alerts = len(alerts_df)

critical_alerts = len(
    alerts_df[
        alerts_df["severity"] == "CRITICAL"
    ]
)

high_alerts = len(
    alerts_df[
        alerts_df["severity"] == "HIGH"
    ]
)

medium_alerts = len(
    alerts_df[
        alerts_df["severity"] == "MEDIUM"
    ]
)

# =====================================================
# SECURITY SCORE
# =====================================================

security_score = max(
    0,
    100 -
    (
        critical_alerts * 0.5 +
        high_alerts * 0.2 +
        medium_alerts * 0.05
    )
)

security_score = round(
    security_score,
    1
)

# =====================================================
# THREAT LEVEL
# =====================================================

if security_score >= 80:

    threat_level = "LOW"

elif security_score >= 50:

    threat_level = "MEDIUM"

else:

    threat_level = "HIGH"

# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">

<h1>🔒 Security Operations Center</h1>

<p>
Real-Time Vehicle Security &
Threat Monitoring
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# KPI CARDS
# =====================================================

c1,c2,c3,c4 = st.columns(4)

metrics = [
    (
        "Security Score",
        security_score
    ),
    (
        "Total Alerts",
        total_alerts
    ),
    (
        "Critical Threats",
        critical_alerts
    ),
    (
        "Active Vehicles",
        len(vehicles_df)
    )
]

for col,(title,value) in zip(
    [c1,c2,c3,c4],
    metrics
):

    with col:

        st.markdown(f"""
        <div class="card">

        <div class="metric-title">
        {title}
        </div>

        <div class="metric-value">
        {value}
        </div>

        </div>
        """, unsafe_allow_html=True)

# =====================================================
# SCORE + THREAT LEVEL
# =====================================================

left,right = st.columns(2)

with left:

    st.markdown(
        "<div class='section'>🛡 Security Score</div>",
        unsafe_allow_html=True
    )

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=security_score,

            gauge={
                "axis":{
                    "range":[0,100]
                },

                "bar":{
                    "color":"#A855F7"
                },

                "steps":[
                    {
                        "range":[0,40],
                        "color":"#7F1D1D"
                    },
                    {
                        "range":[40,70],
                        "color":"#78350F"
                    },
                    {
                        "range":[70,100],
                        "color":"#14532D"
                    }
                ]
            }
        )
    )

    gauge.update_layout(
        paper_bgcolor="#121826",
        font_color="white",
        height=300
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

with right:

    st.markdown(
        "<div class='section'>🚨 Threat Level</div>",
        unsafe_allow_html=True
    )

    if threat_level == "LOW":

        st.markdown("""
        <div class='threat-low'>
        <h2>🟢 LOW RISK</h2>
        Fleet operating normally
        </div>
        """, unsafe_allow_html=True)

    elif threat_level == "MEDIUM":

        st.markdown("""
        <div class='threat-medium'>
        <h2>🟡 MEDIUM RISK</h2>
        Monitor fleet activity
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class='threat-high'>
        <h2>🔴 HIGH RISK</h2>
        Immediate action required
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    s1,s2,s3 = st.columns(3)

    with s1:
        st.metric(
            "Geofence",
            len(
                alerts_df[
                    alerts_df["alert_type"]
                    ==
                    "Geofence Violation"
                ]
            )
        )

    with s2:
        st.metric(
            "Theft",
            len(
                alerts_df[
                    alerts_df["alert_type"]
                    ==
                    "Theft Alert"
                ]
            )
        )

    with s3:
        st.metric(
            "Overspeed",
            len(
                alerts_df[
                    alerts_df["alert_type"]
                    ==
                    "Overspeed"
                ]
            )
        )

# =====================================================
# ANALYTICS
# =====================================================

st.markdown(
    "<div class='section'>📊 Threat Analytics</div>",
    unsafe_allow_html=True
)

left,right = st.columns(2)

with left:

    pie = px.pie(
        alerts_df,
        names="severity",
        hole=0.6,
        color="severity",
        color_discrete_map={
            "CRITICAL":"#EF4444",
            "HIGH":"#A855F7",
            "MEDIUM":"#FACC15",
            "LOW":"#22C55E"
        }
    )

    pie.update_layout(
        paper_bgcolor="#121826",
        font_color="white",
        height=350
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

with right:

    bar = px.histogram(
        alerts_df,
        x="alert_type",
        color="severity",
        color_discrete_map={
            "CRITICAL":"#EF4444",
            "HIGH":"#A855F7",
            "MEDIUM":"#FACC15",
            "LOW":"#22C55E"
        }
    )

    bar.update_layout(
        paper_bgcolor="#121826",
        plot_bgcolor="#121826",
        font_color="white",
        height=350
    )

    st.plotly_chart(
        bar,
        use_container_width=True
    )

# =====================================================
# OPERATIONS FEED
# =====================================================

st.markdown(
    "<div class='section'>📡 Security Operations Feed</div>",
    unsafe_allow_html=True
)

left,right = st.columns([2,1])

with left:

    recent = alerts_df.tail(5)

    for _, row in recent.iterrows():

        severity = str(
            row["severity"]
        )

        msg = (
            f"{row['vehicle_id']} | "
            f"{row['alert_type']} | "
            f"{row['message']}"
        )

        if severity == "CRITICAL":

            st.error(msg)

        elif severity == "HIGH":

            st.warning(msg)

        else:

            st.info(msg)

with right:

    st.markdown(
        "<div class='section'>🔴 Critical Vehicles</div>",
        unsafe_allow_html=True
    )

    critical_df = alerts_df[
        alerts_df["severity"]
        ==
        "CRITICAL"
    ]

    vehicles = (
        critical_df["vehicle_id"]
        .drop_duplicates()
        .tail(5)
    )

    if len(vehicles) > 0:

        for vehicle in vehicles:

            st.error(vehicle)

    else:

        st.success(
            "No critical threats"
        )

# =====================================================
# SECURITY LOG
# =====================================================

st.markdown(
    "<div class='section'>📋 Security Log</div>",
    unsafe_allow_html=True
)

with st.expander(
    "View Full Security Log",
    expanded=False
):

    st.dataframe(
        alerts_df.tail(200),
        use_container_width=True,
        height=400
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "SmartFleet Guard • Enterprise Security Operations Center"
)