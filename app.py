import streamlit as st
import requests as xp
url="http://localhost:8086/api/v3/"
Accept: application/json
Accept: application/json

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
        import pandas as pd
        @st.cache_data
        def load_airports():
            url = "https://raw.githubusercontent.com/jpatokal/openflights/master/data/airports.dat"
            cols = ["id","name","city","country","iata","icao","lat","lon","alt","tz","dst","tzdb","type","source"]
            df = pd.read_csv(url, names=cols, header=None)
            return {row.icao: (row.lat, row.lon) for row in df.itertuples() if row.icao}
            airports = load_airports()

