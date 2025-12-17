import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

@st.cache_data
def load_data():
    return pd.read_excel("physical_site_count.xlsx")

df = load_data()

st.title("Engineering Site Search System")

site_id = st.text_input("Enter Site ID (e.g. DH0009)")

if site_id:
    site = df[df["Site ID"] == site_id]  # <-- use exact column name

    if site.empty:
        st.error("Site not found")
    else:
        st.success("Site found")

        # ✅ EVERYTHING BELOW USES site → MUST BE HERE
        st.subheader("Site Information")
        st.dataframe(site.T)

        lat = site.iloc[0]["Latitude"]
        lon = site.iloc[0]["Longitude"]

        m = folium.Map(location=[lat, lon], zoom_start=14)

        folium.Marker(
            [lat, lon],
            popup=f"Site ID: {site_id}",
            icon=folium.Icon(color="blue", icon="info-sign")
        ).add_to(m)

        st_folium(m, width=700, height=500)
