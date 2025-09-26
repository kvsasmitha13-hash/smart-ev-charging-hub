import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import random
import datetime

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Smart EV Charging Hub", layout="wide")

st.title("⚡ Smart EV Charging Hub")
st.caption("Find, Book, and Go Green with EV Charging Stations")

# ---------------- SAMPLE DATA ----------------
data = pd.DataFrame([
    {"name": "GreenVolt Station", "lat": 13.0827, "lon": 80.2707, "speed": "Fast", "price": 12, "available": True, "green_score": 90},
    {"name": "EcoCharge Point", "lat": 13.0735, "lon": 80.2565, "speed": "Standard", "price": 8, "available": False, "green_score": 75},
    {"name": "SunSpark Hub", "lat": 13.0650, "lon": 80.2400, "speed": "Fast", "price": 10, "available": True, "green_score": 85},
])

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("🔍 Filter Stations")
speed = st.sidebar.selectbox("Speed", ["All", "Fast", "Standard"])
max_price = st.sidebar.slider("Max Price (₹)", 5, 20, 15)
min_green = st.sidebar.slider("Min Green Score", 50, 100, 70)

# Apply filters
filtered = data.copy()
if speed != "All":
    filtered = filtered[filtered["speed"] == speed]
filtered = filtered[(filtered["price"] <= max_price) & (filtered["green_score"] >= min_green)]

# ---------------- MAP DISPLAY ----------------
st.header("🗺 Nearby Charging Stations")
m = folium.Map(location=[13.0827, 80.2707], zoom_start=13)

for _, row in filtered.iterrows():
    popup = f"""
    <b>{row['name']}</b><br>
    Speed: {row['speed']}<br>
    Price: ₹{row['price']}<br>
    Green Score: {row['green_score']}<br>
    {'Available ✅' if row['available'] else 'Not Available ❌'}
    """
    icon_color = "green" if row["available"] else "red"
    folium.Marker(
        [row["lat"], row["lon"]],
        popup=popup,
        icon=folium.Icon(color=icon_color)
    ).add_to(m)

st_folium(m, width=700, height=500)

# ---------------- BOOKING SYSTEM ----------------
st.subheader("📅 Book a Charging Slot")
station = st.selectbox("Choose a Station", filtered["name"])
time = st.time_input("Select Time", value=datetime.datetime.now().time())

if st.button("Reserve Slot"):
    st.success(f"Slot booked at *{station}* for *{time}*")
    st.info("This will later connect to n8n for notifications 📩")

# ---------------- PREDICTIVE AVAILABILITY ----------------
st.subheader("🔮 Predictive Availability")
predicted = random.choice(filtered["name"].tolist())
st.info(f"Prediction: *{predicted}* will be free in the next 30 mins.")

# ---------------- ECO POINTS ----------------
st.subheader("🏆 Eco Points Leaderboard")
points = random.randint(10, 100)
st.metric("Your Points", points)

if points > 50:
    st.balloons()

# ---------------- EMERGENCY SOS ----------------
st.subheader("🚨 Emergency SOS")
if st.button("Send SOS"):
    st.warning("⚠ SOS alert sent! A nearby station will assist you.")
