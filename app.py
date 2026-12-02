import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="NagaraGuard AI", page_icon="🌧️", layout="wide")

st.title("🌧️ NagaraGuard AI")
st.subheader("Urban Flood Prediction & Road Risk Analytics")
st.caption("Demonstration prototype • Uses transparent rule-based scoring and sample locations, not a trained/validated ML model.")

def clamp(x, lo=0, hi=100):
    return max(lo, min(hi, x))

def predict_risk(rainfall, water_level, humidity, drainage, temperature):
    # Transparent demo scoring. Replace with a trained model for research-grade predictions.
    rain_score = clamp(rainfall / 150 * 40)
    water_score = clamp(water_level / 100 * 35)
    drainage_score = clamp((100 - drainage) / 100 * 15)
    humidity_score = clamp((humidity - 50) / 50 * 7)
    temp_score = clamp(abs(temperature - 27) / 20 * 3)
    score = round(clamp(rain_score + water_score + drainage_score + humidity_score + temp_score))
    if score >= 75:
        label = "CRITICAL"
    elif score >= 50:
        label = "HIGH"
    elif score >= 25:
        label = "MODERATE"
    else:
        label = "LOW"
    factors = {
        "Rainfall contribution": round(rain_score, 1),
        "Water-level contribution": round(water_score, 1),
        "Poor-drainage contribution": round(drainage_score, 1),
        "Humidity contribution": round(humidity_score, 1),
        "Temperature contribution": round(temp_score, 1),
    }
    return score, label, factors

with st.sidebar:
    st.header("Live scenario inputs")
    rainfall = st.slider("Rainfall (mm/hour)", 0, 150, 45)
    water = st.slider("Water level / accumulation (%)", 0, 100, 30)
    humidity = st.slider("Humidity (%)", 0, 100, 75)
    drainage = st.slider("Drainage effectiveness (%)", 0, 100, 65)
    temperature = st.slider("Temperature (°C)", 10, 45, 27)
    st.markdown("---")
    st.caption("Adjust the inputs to demonstrate how risk changes.")

score, label, factors = predict_risk(rainfall, water, humidity, drainage, temperature)
colors = {"LOW":"#2e8b57", "MODERATE":"#d6a400", "HIGH":"#e87524", "CRITICAL":"#c62828"}

c1, c2, c3 = st.columns(3)
c1.metric("Flood risk score", f"{score}/100")
c2.metric("Risk category", label)
c3.metric("Updated", datetime.now().strftime("%H:%M:%S"))

st.markdown(
    f"<div style='padding:14px;border-radius:10px;background:{colors[label]};color:white;font-size:20px;font-weight:700'>"
    f"{label} FLOOD RISK</div>", unsafe_allow_html=True
)

left, right = st.columns([1, 1])
with left:
    st.subheader("Risk factor explanation")
    fdf = pd.DataFrame({"Factor": list(factors.keys()), "Contribution": list(factors.values())})
    fig = px.bar(fdf, x="Contribution", y="Factor", orientation="h",
                 title="Illustrative contribution to demo risk score")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("These are components of the prototype scoring formula, not SHAP values.")

with right:
    st.subheader("Recommended response")
    if label == "CRITICAL":
        actions = ["Issue an immediate local flood warning.", "Restrict access to waterlogged road segments.",
                   "Notify emergency-response teams.", "Monitor water levels continuously."]
    elif label == "HIGH":
        actions = ["Send a high-risk advisory to nearby residents.", "Inspect drains and underpasses.",
                   "Prepare traffic diversions.", "Increase monitoring frequency."]
    elif label == "MODERATE":
        actions = ["Monitor rainfall and water accumulation.", "Inspect vulnerable drains.",
                   "Prepare public advisories if rainfall intensifies."]
    else:
        actions = ["Continue routine monitoring.", "Keep drainage channels clear.",
                   "Reassess if rainfall or water level rises."]
    for item in actions:
        st.write("• " + item)

st.markdown("---")
st.subheader("Bengaluru demonstration locations")
locations = pd.DataFrame([
    {"Location":"Central Bengaluru (sample)", "lat":12.9716, "lon":77.5946, "Risk score":score},
    {"Location":"East Bengaluru (sample)", "lat":12.9784, "lon":77.6408, "Risk score":clamp(score+8)},
    {"Location":"South Bengaluru (sample)", "lat":12.9250, "lon":77.5838, "Risk score":clamp(score-12)},
    {"Location":"North Bengaluru (sample)", "lat":13.0358, "lon":77.5970, "Risk score":clamp(score-5)},
])
locations["Risk category"] = locations["Risk score"].apply(
    lambda x: "CRITICAL" if x >= 75 else "HIGH" if x >= 50 else "MODERATE" if x >= 25 else "LOW"
)
st.map(locations, latitude="lat", longitude="lon", size="Risk score", color=None)
st.dataframe(locations[["Location", "Risk score", "Risk category"]], use_container_width=True, hide_index=True)
st.caption("Map pins are illustrative demonstration points. They are not live sensor readings or verified flood observations.")

st.markdown("---")
st.subheader("Scenario details")
scenario = pd.DataFrame([{
    "Rainfall (mm/hr)": rainfall, "Water accumulation (%)": water,
    "Humidity (%)": humidity, "Drainage effectiveness (%)": drainage,
    "Temperature (°C)": temperature, "Risk score": score, "Category": label
}])
st.dataframe(scenario, use_container_width=True, hide_index=True)
st.download_button("Download current scenario (CSV)", scenario.to_csv(index=False), "nagaraguard_scenario.csv", "text/csv")

with st.expander("About this prototype / academic demonstration"):
    st.write("""
    This is an interactive proof-of-concept for demonstrating the NagaraGuard AI workflow.
    The score is generated by an explicit weighted rule-based formula. It is not a trained
    Random Forest/XGBoost model, does not ingest live AWS/IoT sensor feeds, and does not
    provide operational emergency guidance. Replace the scoring function with a validated
    model and connect verified rainfall, drainage, water-level and road-network data before
    making real-world claims.
    """)
