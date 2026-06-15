import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Alert Center",
    page_icon="🚨",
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
        #DC2626,
        #EC4899
    );

    padding:30px;
    border-radius:20px;
    margin-bottom:20px;

    box-shadow:
    0 0 25px rgba(
        239,68,68,0.4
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

    box-shadow:
    0 0 15px rgba(
        168,85,247,0.1
    );
}

.metric-title{
    color:#94A3B8;
    font-size:14px;
}

.metric-value{
    color:white;
    font-size:34px;
    font-weight:bold;
}

.section{
    color:white;
    font-size:24px;
    font-weight:700;
    margin-top:15px;
    margin-bottom:10px;
}

.alert-box{
    background:#121826;
    padding:12px;
    border-radius:10px;
    margin-bottom:8px;
    color:white;
    border-left:4px solid #A855F7;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD DATA
# =====================================================

try:
    alerts_df = pd.read_csv("data/alerts.csv")
except:
    st.error("alerts.csv not found")
    st.stop()

# =====================================================
# FIX MISSING MESSAGE COLUMN
# =====================================================

if "message" not in alerts_df.columns:

    alerts_df["message"] = (
        alerts_df["alert_type"]
        .astype(str)
        + " detected"
    )

# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">

<h1>🚨 Security Alert Center</h1>

<p>
Real-Time Alert Monitoring & Threat Detection
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# FILTERS
# =====================================================

f1,f2 = st.columns(2)

severity_filter = f1.selectbox(
    "Filter Severity",
    ["All","CRITICAL","HIGH","MEDIUM","LOW"]
)

vehicle_list = (
    ["All"] +
    sorted(
        alerts_df["vehicle_id"]
        .dropna()
        .unique()
        .tolist()
    )
)

vehicle_filter = f2.selectbox(
    "Filter Vehicle",
    vehicle_list
)

filtered_df = alerts_df.copy()

if severity_filter != "All":

    filtered_df = filtered_df[
        filtered_df["severity"]
        ==
        severity_filter
    ]

if vehicle_filter != "All":

    filtered_df = filtered_df[
        filtered_df["vehicle_id"]
        ==
        vehicle_filter
    ]

# =====================================================
# KPI METRICS
# =====================================================

total_alerts = len(filtered_df)

critical = len(
    filtered_df[
        filtered_df["severity"] == "CRITICAL"
    ]
)

high = len(
    filtered_df[
        filtered_df["severity"] == "HIGH"
    ]
)

medium = len(
    filtered_df[
        filtered_df["severity"] == "MEDIUM"
    ]
)

# =====================================================
# KPI CARDS
# =====================================================

c1,c2,c3,c4 = st.columns(4)

metrics = [
    ("Total Alerts", total_alerts),
    ("Critical", critical),
    ("High", high),
    ("Medium", medium)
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
# CHARTS
# =====================================================

left,right = st.columns(2)

with left:

    st.markdown(
        "<div class='section'>📊 Alert Distribution</div>",
        unsafe_allow_html=True
    )

    fig1 = px.pie(
        filtered_df,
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

    fig1.update_layout(
        paper_bgcolor="#121826",
        font_color="white",
        height=350
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:

    st.markdown(
        "<div class='section'>🚨 Alert Types</div>",
        unsafe_allow_html=True
    )

    fig2 = px.histogram(
        filtered_df,
        x="alert_type",
        color="severity",
        color_discrete_map={
            "CRITICAL":"#EF4444",
            "HIGH":"#A855F7",
            "MEDIUM":"#FACC15",
            "LOW":"#22C55E"
        }
    )

    fig2.update_layout(
        paper_bgcolor="#121826",
        plot_bgcolor="#121826",
        font_color="white",
        height=350
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# =====================================================
# RECENT ALERTS + CRITICAL VEHICLES
# =====================================================

left,right = st.columns([2,1])

# -----------------------------------------------------

with left:

    st.markdown(
        "<div class='section'>📡 Recent Alerts</div>",
        unsafe_allow_html=True
    )

    recent = filtered_df.tail(5)

    for _, row in recent.iterrows():

        severity = str(row["severity"])

        if severity == "CRITICAL":
            icon = "🔴"

        elif severity == "HIGH":
            icon = "🟣"

        elif severity == "MEDIUM":
            icon = "🟡"

        else:
            icon = "🟢"

        st.markdown(
            f"""
            <div class="alert-box">

            {icon}
            <b>{row['vehicle_id']}</b>

            |
            {row['alert_type']}

            |
            {row['message']}

            </div>
            """,
            unsafe_allow_html=True
        )

# -----------------------------------------------------

with right:

    st.markdown(
        "<div class='section'>🚨 Critical Vehicles</div>",
        unsafe_allow_html=True
    )

    critical_df = filtered_df[
        filtered_df["severity"]
        ==
        "CRITICAL"
    ]

    if len(critical_df) > 0:

        latest = (
            critical_df
            .tail(5)
        )

        for vehicle in latest["vehicle_id"]:

            st.error(vehicle)

    else:

        st.success(
            "No critical vehicles"
        )

# =====================================================
# ALERT HISTORY
# =====================================================

st.markdown(
    "<div class='section'>📋 Alert History</div>",
    unsafe_allow_html=True
)

with st.expander(
    "Click to View Full Alert History",
    expanded=False
):

    st.dataframe(
        filtered_df.sort_index(
            ascending=False
        ),
        use_container_width=True,
        height=450
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "SmartFleet Guard • Enterprise Security Operations Center"
)