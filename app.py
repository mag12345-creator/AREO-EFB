import streamlit as st

st.title("AREO EFB")
import requests
url = "https://data.vatsim.net/v3/vatsim-data.json"
response=requests.get(url)
data=response.json()
tail=st.text_input("YOUR CALLSIGN")
for pilot in data["pilots"]:
    if pilot["callsign"]==tail:
       arrival=pilot["flight_plan"]["arrival"]
       route=pilot["flight_plan"]["route"]
       st.write(f"Route: {route}")
       st.write(f"Arrival: {arrival}")
from xpc import XPlaneConnect
client = XPlaneConnect()
dist = client.getDREF("AirbusFBW/DistToDest")
