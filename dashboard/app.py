import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
from streamlit_autorefresh import st_autorefresh

from datetime import datetime

from api import get_incidents


st.caption(
    f"Last Updated : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)

st.set_page_config(
    page_title="RAAHI Dashboard",
    layout="wide"
)

st_autorefresh(
    interval=5000,   # Refresh every 5 seconds
    key="raahi_refresh"
)
st.title("🚗 RAAHI Smart Accident Detection System")

data = get_incidents()

df = pd.DataFrame(data)
latest = None

if not df.empty:
    latest = df.iloc[-1]

if len(df) > 0:

    latest = df.iloc[-1]
    if latest is not None and latest["status"] == "CRASH":

        st.error(f"🚨 ACTIVE CRASH DETECTED • Vehicle {latest['vehicle_id']} • Incident #{latest['id']}")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "🚗 Vehicle",
            latest["vehicle_id"]
        )

        col2.metric(
            "⚡ Speed",
            f"{latest['speed']:.1f} km/h"
        )

        col3.metric(
            "🚨 Status",
            latest["status"]
        )

        col4.metric(
            "🆔 Incident",
            latest["id"]
        )

        st.warning(
            f"""
    📍 **Location**

    Latitude : **{latest['latitude']:.6f}**

    Longitude : **{latest['longitude']:.6f}**
    """
        )
with st.sidebar:

    st.title("🚗 RAAHI")
    
    st.success("Backend Connected")

    st.metric(
        "Total Incidents",
        len(df)
    )

    st.metric(
        "Vehicle",
        latest["vehicle_id"]
    )

    st.metric(
        "Status",
        latest["status"]
    )

    st.markdown("---")

    st.write("Version 1.0")

st.divider()
st.header("📍 Live Accident Map")
if latest["status"] == "CRASH":

    st.error(
        f"""
🚨 EMERGENCY

Vehicle : {latest["vehicle_id"]}

Location :
{latest["latitude"]},
{latest["longitude"]}

Status :
{latest["status"]}
"""
    )
m = folium.Map(
    location=[
        latest["latitude"],
        latest["longitude"]
    ],
    zoom_start=16
)
folium.Marker(
    location=[
        latest["latitude"],
        latest["longitude"]
    ],
    popup=f"""
Vehicle : {latest["vehicle_id"]}

Status : {latest["status"]}

Speed : {latest["speed"]}
""",
    tooltip="🚨 Accident",
    icon=folium.Icon(
        color="red",
        icon="warning-sign"
    )
).add_to(m)

st_folium(
    m,
    width=1200,
    height=500
)

st.header("📊 Analytics")

st.subheader("📍 Crash Location")

c1, c2 = st.columns(2)

c1.metric(
    "Latitude",
    f"{latest['latitude']:.6f}"
)

c2.metric(
    "Longitude",
    f"{latest['longitude']:.6f}"
)

st.subheader("🚗 Speed Distribution")

fig = px.histogram(
    df,
    x="speed",
    nbins=10,
    title="Vehicle Speed Distribution"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("🚨 Incident Status")

status_count = df["status"].value_counts()

fig2 = px.pie(
    values=status_count.values,
    names=status_count.index,
    title="Incident Status Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("🚗 Vehicle Speed")

fig3 = px.bar(
    df,
    x="vehicle_id",
    y="speed",
    color="status",
    title="Speed by Vehicle"
)

st.plotly_chart(fig3, use_container_width=True)

st.header("🔍 Search Incidents")

search_vehicle = st.text_input(
    "Search by Vehicle ID",
    placeholder="Example: VH001"
)
status = st.selectbox(
    "Filter by Status",
    ["ALL", "CRASH", "NORMAL", "HARD_BRAKE"]
)
speed = st.slider(
    "Maximum Speed",
    0,
    120,
    120
)

filtered_df = df.copy()
filtered_df = filtered_df[
    filtered_df["speed"] <= speed
]
if status != "ALL":
    filtered_df = filtered_df[
        filtered_df["status"] == status
    ]
    
if search_vehicle:
    filtered_df = filtered_df[
        filtered_df["vehicle_id"]
        .str.contains(search_vehicle, case=False)
    ]
    
    
st.subheader("📋 Incident History")
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Incident Report",
    data=csv,
    file_name="raahi_incidents.csv",
    mime="text/csv"
)
st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)