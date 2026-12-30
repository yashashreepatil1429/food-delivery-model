import streamlit as st
import requests

st.set_page_config(
    page_title="SwiftDrop | Delivery AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

API_URL = "http://my-backend-model:8000/predict"

# ---------------- STYLE ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;800&family=Manrope:wght@400;600;800&display=swap');
.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, rgba(122,62,157,.38), transparent 45%),
        radial-gradient(ellipse at 90% 100%, rgba(20,110,120,.30), transparent 45%),
        #100b1c;
    color: #f6f1e7;
    font-family: 'Manrope', sans-serif;
}
.block-container { max-width: 1180px; padding-top: 1.5rem; }
#MainMenu, footer, header { visibility: hidden; }
.stApp p, .stApp label { font-family: 'Manrope', sans-serif; color: #f6f1e7; }
.stApp h1, .stApp h3 { font-family: 'Playfair Display', serif; color: #f6f1e7; }

.hero {
    text-align: center;
    padding: 46px 24px 28px;
    border-radius: 28px;
    border: 1px solid rgba(233,196,106,.45);
    background: linear-gradient(145deg, rgba(255,255,255,.07), rgba(255,255,255,.01));
    box-shadow: 0 30px 80px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.12);
}
.hero h1 {
    font-size: clamp(42px, 7vw, 78px);
    margin: 0;
    padding: 0;
    background: linear-gradient(100deg, #b8892f, #ffe9ad, #e9c46a, #fff6d6, #b8892f);
    background-size: 250% auto;
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shine 6s linear infinite;
}
.hero p { color: #cfc6dc; font-size: 17px; }
.road { position: relative; height: 56px; margin: 18px 3% 0; }
.road::before {
    content: ""; position: absolute; left: 40px; right: 40px; top: 30px;
    border-top: 3px dashed rgba(233,196,106,.55);
}
.stop { position: absolute; top: 10px; font-size: 28px; }
.rider {
    position: absolute; top: 8px; font-size: 32px;
    animation: ride 5s ease-in-out infinite;
}
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px,1fr)); gap: 16px; margin: 22px 0; }
.stat {
    text-align: center; padding: 18px; border-radius: 18px;
    background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.10);
}
.stat b { display: block; font: 800 30px 'Playfair Display', serif; color: #e9c46a; }
.stat small { color: #bdb3cc; font-size: 13px; }

.st-key-order, .st-key-partner {
    background: rgba(255,255,255,.045);
    border-color: rgba(233,196,106,.28) !important;
    border-radius: 22px;
    padding: 10px 14px;
    backdrop-filter: blur(14px);
    box-shadow: 0 18px 45px rgba(0,0,0,.35);
}
div[data-baseweb="select"] > div {
    background: #1d1530; border-color: #4b3b68; border-radius: 12px; color: #fff;
}
[data-testid="stSlider"] [role="slider"] { background: #ffe9ad; box-shadow: 0 0 14px #e9c46a; }

.stButton > button {
    width: 100%; height: 62px; border: 0; border-radius: 40px;
    background: linear-gradient(100deg, #c99a3b, #ffe9ad, #c99a3b);
    background-size: 200% auto;
    transition: .4s;
}
.stButton > button p { color: #1a1024; font-size: 18px; font-weight: 800; }
.stButton > button:hover { background-position: right center; box-shadow: 0 0 34px rgba(233,196,106,.5); }

.result {
    text-align: center; margin: 26px 0; padding: 34px;
    animation: pop .7s cubic-bezier(.2,1.4,.4,1);
}
.ring {
    width: 260px; height: 260px; margin: 0 auto 18px; border-radius: 50%;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    background:
        radial-gradient(#171027 62%, transparent 63%),
        conic-gradient(#e9c46a, #fff1c4, #8e5bb5, #2a9d8f, #e9c46a);
    box-shadow: 0 0 60px rgba(233,196,106,.35);
}
.ring b { font: 800 66px 'Playfair Display', serif; color: #ffe9ad; line-height: 1; }
.ring span { color: #cfc6dc; }

@keyframes shine { to { background-position: 250% center; } }
@keyframes ride { from { left: 6%; } 80%, to { left: 87%; } }
@keyframes pop { from { opacity: 0; transform: scale(.7); } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
</style>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
<h1>SwiftDrop AI</h1>
<p>Know when the food will arrive, before the rider leaves the kitchen.</p>
<div class="road">
<span class="stop" style="left:0">🍽️</span>
<span class="rider"><span style="display:inline-block;transform:scaleX(-1)">🛵</span></span>
<span class="stop" style="right:0">🏠</span>
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUTS ----------------
left, right = st.columns(2, gap="large")

with left:
    with st.container(border=True, key="order"):
        st.markdown("### 📍 Order details")
        distance = st.slider("Delivery distance (km)", 1.0, 30.0, 8.5, 0.5)
        preparation = st.slider("Food preparation time (minutes)", 5, 90, 20)
        order_type = st.selectbox("Order type", ["Regular", "Express"])
        traffic = st.selectbox("Traffic condition", ["Low", "Medium", "High"])
        weather = st.selectbox("Weather condition", ["Clear", "Cloudy", "Rainy", "Foggy"])

with right:
    with st.container(border=True, key="partner"):
        st.markdown("### 🛵 Delivery partner")
        vehicle = st.selectbox("Vehicle type", ["Bike", "Scooter", "Car", "Bicycle"])
        experience = st.slider("Experience (years)", 0, 20, 2)
        time_of_day = st.selectbox("Time of day", ["Morning", "Afternoon", "Evening", "Night"])
        day_type = st.selectbox("Day type", ["Weekday", "Weekend"])

# ---------------- PREDICTION ----------------
if st.button("Predict delivery time", use_container_width=True):
    payload = {
        "distance_km": distance,
        "preparation_time_min": preparation,
        "traffic_level": traffic,
        "weather": weather,
        "vehicle_type": vehicle,
        "time_of_day": time_of_day,
        "day_type": day_type,
        "delivery_person_experience_years": experience,
        "order_type": order_type,
    }

    with st.spinner("Calculating your delivery time..."):
        try:
            response = requests.post(API_URL, json=payload, timeout=30)

            if response.status_code == 200:
                minutes = response.json()["predicted_delivery_time_min"]
                st.balloons()
                st.markdown(f"""
<div class="result">
<div class="ring"><b>{round(float(minutes))}</b><span>minutes</span></div>
<p>Predicted time: {minutes} minutes for {distance} km in {traffic.lower()} traffic</p>
</div>
""", unsafe_allow_html=True)
            else:
                st.error(f"API error {response.status_code}: {response.text}")

        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to FastAPI. Check that the API is running on port 8000.")
        except requests.exceptions.Timeout:
            st.error("The API request timed out. Please try again.")
        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.markdown(
    "<p style='text-align:center;opacity:.6;margin-top:40px'>"
    "Built with Python, FastAPI, Streamlit and scikit-learn</p>",
    unsafe_allow_html=True,
)