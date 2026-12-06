import streamlit as st
import requests
from xpc import XPlaneConnect

st.title("AREO EFB")

try:
    client = XPlaneConnect()
    dist = client.getDREF("AirbusFBW/DistToDest")
    fms_dist = dist[0]
    st.write(f"FMS Distance to Dest: {fms_dist:.1f} nm")
except Exception as e:
    st.write("Not connected to X-Plane")
    fms_dist = None

url = "https://data.vatsim.net/v3/vatsim-data.json"
response = requests.get(url)
data = response.json()

tail = st.text_input("YOUR CALLSIGN")

for pilot in data["pilots"]:
    if pilot["callsign"] == tail:
        arrival = pilot["flight_plan"]["arrival"]
        route = pilot["flight_plan"]["route"]
        st.write(f"Route: {route}")
        st.write(f"Arrival: {arrival}")
