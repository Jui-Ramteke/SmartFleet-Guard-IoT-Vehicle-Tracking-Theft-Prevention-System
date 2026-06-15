import streamlit as st

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="SmartFleet Guard",
    page_icon="🚗",
    layout="wide"
)

# ==========================================================
# CSS
# ==========================================================

st.markdown("""
<style>

.stApp{
    background:#050816;
}

/* Hide Streamlit Menu */

#MainMenu{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

/* HERO */

.hero{
    background:
    linear-gradient(
        135deg,
        #111827,
        #1E1B4B,
        #312E81
    );

    border-radius:30px;

    padding:50px;

    border:1px solid rgba(
        168,85,247,0.3
    );

    box-shadow:
    0 0 50px rgba(
        168,85,247,0.25
    );

    margin-bottom:30px;
}

.hero-title{
    color:white;
    font-size:64px;
    font-weight:800;
    line-height:1.1;
}

.hero-subtitle{
    color:#A5B4FC;
    font-size:22px;
    margin-top:15px;
}

.hero-text{
    color:#CBD5E1;
    font-size:18px;
    margin-top:20px;
}

/* Buttons */

.btn-purple{
    background:
    linear-gradient(
        90deg,
        #7C3AED,
        #A855F7
    );

    color:white;

    padding:14px;

    text-align:center;

    border-radius:15px;

    font-weight:bold;

    margin-top:20px;
}

.btn-dark{
    background:#111827;

    color:white;

    padding:14px;

    text-align:center;

    border-radius:15px;

    border:1px solid #334155;

    font-weight:bold;

    margin-top:20px;
}

/* KPI */

.kpi-card{

    background:
    linear-gradient(
        145deg,
        #111827,
        #0F172A
    );

    border-radius:25px;

    padding:25px;

    border:1px solid rgba(
        168,85,247,0.2
    );

    box-shadow:
    0 0 25px rgba(
        168,85,247,0.1
    );

    text-align:center;
}

.kpi-title{
    color:#94A3B8;
    font-size:15px;
}

.kpi-value{
    color:white;
    font-size:42px;
    font-weight:bold;
}

/* Features */

.feature-card{

    background:
    linear-gradient(
        145deg,
        #111827,
        #0F172A
    );

    border-radius:20px;

    padding:25px;

    text-align:center;

    border:1px solid rgba(
        255,255,255,0.05
    );
}

.feature-title{
    color:white;
    font-size:20px;
    font-weight:700;
}

.feature-text{
    color:#94A3B8;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# HERO
# ==========================================================

left,right = st.columns([1.3,1])

with left:

    st.markdown("""
    <div class="hero">

    <div style="color:#22C55E;font-size:18px;">
    🛡 Next-Gen Fleet Protection
    </div>

    <br>

    <div class="hero-title">
    SmartFleet Guard
    </div>

    <div class="hero-subtitle">
    IoT Vehicle Tracking & Theft Prevention Platform
    </div>

    <div class="hero-text">
    Real-time GPS tracking, theft detection,
    geofence monitoring, fleet analytics,
    route intelligence and enterprise security
    in one powerful platform.
    </div>

    </div>
    """, unsafe_allow_html=True)

with right:

    st.image(
        "https://images.unsplash.com/photo-1519003722824-194d4455a60c",
        use_container_width=True
    )

# ==========================================================
# BUTTONS
# ==========================================================

b1,b2 = st.columns(2)

with b1:

    st.markdown("""
    <div class="btn-purple">
    🗺 Open Fleet Map
    </div>
    """, unsafe_allow_html=True)

with b2:

    st.markdown("""
    <div class="btn-dark">
    📊 Explore Dashboard
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ==========================================================
# KPI
# ==========================================================

c1,c2,c3,c4 = st.columns(4)

cards = [
    ("🚗 Total Vehicles","5"),
    ("🚨 Active Alerts","12"),
    ("🛡 Security Score","92%"),
    ("📍 Distance Today","1248 km")
]

for col,(title,value) in zip(
    [c1,c2,c3,c4],
    cards
):

    with col:

        st.markdown(f"""
        <div class="kpi-card">

        <div class="kpi-title">
        {title}
        </div>

        <div class="kpi-value">
        {value}
        </div>

        </div>
        """, unsafe_allow_html=True)

st.write("")
st.write("")

# ==========================================================
# FEATURES
# ==========================================================

st.subheader("✨ Platform Features")

f1,f2,f3,f4 = st.columns(4)

features = [

(
"📡 Real-Time Tracking",
"GPS updates every 2 seconds"
),

(
"🔒 Theft Detection",
"Detect suspicious movement"
),

(
"📍 Geofence Security",
"Virtual safe zone monitoring"
),

(
"📊 Analytics",
"Fleet insights & trends"
)

]

for col,data in zip(
    [f1,f2,f3,f4],
    features
):

    with col:

        st.markdown(f"""
        <div class="feature-card">

        <div class="feature-title">
        {data[0]}
        </div>

        <br>

        <div class="feature-text">
        {data[1]}
        </div>

        </div>
        """, unsafe_allow_html=True)

# ==========================================================
# BOTTOM SECTION
# ==========================================================

st.write("")
st.write("")

st.markdown("""
### 🚀 Enterprise Fleet Security Platform

SmartFleet Guard is an industry-oriented IoT
Vehicle Tracking & Theft Prevention System featuring:

✅ Real-Time GPS Simulation

✅ Multi-Vehicle Tracking

✅ Interactive Fleet Map

✅ Geofence Detection

✅ Theft Detection

✅ Vehicle Immobilization Simulation

✅ Alert Center

✅ Security Operations Center

✅ Analytics Dashboard

✅ Route History Tracking

✅ CSV/PDF Reporting

✅ Professional Enterprise UI
""")