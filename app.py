import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

from utils.loader import load_scenario
from engine.scheduler import generate_schedule


# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="EV Bus Scheduler",
    page_icon="🚌",
    layout="wide"
)


# ---------------------------------------------------
# CUSTOM STYLE
# ---------------------------------------------------

st.markdown("""
<style>

/* IMPORT FONT */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

/* GLOBAL */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* APP BACKGROUND */
.stApp {
    background-color: #0f172a;
    color: white;
}

/* MAIN CONTAINER */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 95%;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* METRIC CARDS */
[data-testid="metric-container"] {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 15px;
    border-radius: 14px;
}

/* EXPANDERS */
.streamlit-expanderHeader {
    background-color: #1e293b;
    border-radius: 10px;
    font-size: 18px;
}

/* TABLES */
table {
    width: 100% !important;
}

thead tr th {
    background-color: #1e293b !important;
    color: white !important;
    font-size: 15px !important;
}

tbody tr {
    background-color: #0f172a !important;
    color: white !important;
}

/* TITLES */
h1 {
    font-size: 42px;
}

h2, h3 {
    color: #f8fafc;
}

/* SUCCESS */
.stAlert {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("🚌 Electric Bus Charging Scheduler")

st.markdown("""
### Smart Charging Coordination System

This dashboard simulates:
- EV bus movement
- charging station utilization
- charger contention
- operational congestion
- fairness-aware scheduling
""")


# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.title("Control Panel")

scenario_options = {

    "Scenario 1 — Even spacing": {
        "file": "scenario_1.json",
        "description": "Baseline balanced departure intervals."
    },

    "Scenario 2 — Bunched start": {
        "file": "scenario_2.json",
        "description": "Heavy congestion from clustered departures."
    },

    "Scenario 3 — Asymmetric load": {
        "file": "scenario_3.json",
        "description": "Uneven directional traffic."
    },

    "Scenario 4 — Operator-heavy": {
        "file": "scenario_4.json",
        "description": "Dominance of a single operator."
    },

    "Scenario 5 — Worst case convergence": {
        "file": "scenario_5.json",
        "description": "Extreme simultaneous charging contention."
    }
}

selected_label = st.sidebar.selectbox(
    "Choose Simulation Scenario",
    list(scenario_options.keys())
)

selected_scenario = scenario_options[
    selected_label
]["file"]

st.sidebar.info(
    scenario_options[selected_label]["description"]
)


# ---------------------------------------------------
# LOAD SCENARIO
# ---------------------------------------------------

scenario = load_scenario(
    f"scenarios/{selected_scenario}"
)


# ---------------------------------------------------
# SYSTEM OVERVIEW
# ---------------------------------------------------

st.subheader("System Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Buses",
        len(scenario.buses)
    )

with col2:
    st.metric(
        "Battery Range",
        f"{scenario.global_constraints.battery_range_km} km"
    )

with col3:
    st.metric(
        "Charging Time",
        f"{scenario.global_constraints.charging_time_min} mins"
    )

# ---------------------------------------------------
# ROUTE VISUALIZATION
# ---------------------------------------------------

st.subheader("Transit Route Network")

route_stops = []

for stop in scenario.route.stops:
    route_stops.append(stop.id)

cols = st.columns(
    (len(route_stops) * 2) - 1
)

col_index = 0

for index, stop in enumerate(route_stops):

    with cols[col_index]:

        st.markdown(f"""
        <div style="
            background:#1e293b;
            border:2px solid #334155;
            border-radius:16px;
            padding:20px;
            text-align:center;
            font-size:28px;
            font-weight:700;
            color:white;
            box-shadow:0 4px 10px rgba(0,0,0,0.3);
        ">
            {stop}
        </div>
        """, unsafe_allow_html=True)

    col_index += 1

    if index < len(route_stops) - 1:

        with cols[col_index]:

            st.markdown("""
            <div style="
                text-align:center;
                font-size:40px;
                font-weight:bold;
                color:#94a3b8;
                margin-top:12px;
            ">
                ➜
            </div>
            """, unsafe_allow_html=True)

        col_index += 1

# ---------------------------------------------------
# INITIAL CHARGER STATE
# ---------------------------------------------------

charger_state = {
    "A": "00:00",
    "B": "00:00",
    "C": "00:00",
    "D": "00:00"
}


# ---------------------------------------------------
# STORAGE
# ---------------------------------------------------

all_schedules = {}

operator_waits = {}

bus_rankings = []


# ---------------------------------------------------
# GENERATE ALL BUS SCHEDULES
# ---------------------------------------------------

for bus in scenario.buses:

    result = generate_schedule(
        scenario,
        bus,
        charger_state,
        operator_waits
    )

    schedule = result["schedule"]

    bus_wait = result["total_wait"]

    all_schedules[bus.id] = schedule

    bus_rankings.append({
        "Bus": bus.id,
        "Operator": bus.operator,
        "Direction": bus.direction,
        "Total Wait": bus_wait
    })


# ---------------------------------------------------
# BUILD CHARGING TIMELINE DATA
# ---------------------------------------------------

timeline_data = []

for bus_id, schedule in all_schedules.items():

    current_charge_start = None

    current_station = None

    for event in schedule:

        if event["action"] == "charge_start":

            current_charge_start = event["time"]

            current_station = event.get(
                "selected_charger",
                event["stop"]
            )

        if event["action"] == "charge_end":

            timeline_data.append({
                "Bus": bus_id,
                "Station": current_station,
                "Start": current_charge_start,
                "End": event["time"]
            })
# ---------------------------------------------------
# LIVE CHARGER STATUS
# ---------------------------------------------------

st.subheader("Live Charger Status")

station_usage = {}

for row in timeline_data:

    station = row["Station"]

    if station not in station_usage:
        station_usage[station] = 0

    station_usage[station] += 1


charger_cols = st.columns(
    len(charger_state)
)

for index, (
    station,
    next_time
) in enumerate(charger_state.items()):

    usage_count = station_usage.get(
        station,
        0
    )

    status_icon = "🟢"
    status_text = "Available"

    if usage_count >= 2:
        status_icon = "🟡"
        status_text = "Moderate Load"

    if usage_count >= 4:
        status_icon = "🔴"
        status_text = "Heavy Load"

    with charger_cols[index]:

        st.markdown(f"""
        <div style="
            background-color:#1e293b;
            padding:20px;
            border-radius:16px;
            border:1px solid #334155;
            text-align:center;
        ">

        <h1>{status_icon}</h1>

        <h3>Charger {station}</h3>

        <p>{status_text}</p>

        <p>Sessions: {usage_count}</p>

        <p>Next Free: {next_time}</p>

        </div>
        """, unsafe_allow_html=True)


# ---------------------------------------------------
# ANALYTICS
# ---------------------------------------------------

total_wait = 0
total_events = 0

for bus_id, schedule in all_schedules.items():

    for event in schedule:

        total_wait += event["wait_time"]

        total_events += 1


average_wait = 0

if total_events > 0:

    average_wait = round(
        total_wait / total_events,
        2
    )


st.subheader("Simulation Analytics")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Wait Time",
        f"{total_wait} mins"
    )

with col2:
    st.metric(
        "Average Wait/Event",
        f"{average_wait} mins"
    )


# ---------------------------------------------------
# BUS RANKINGS
# ---------------------------------------------------

ranking_df = pd.DataFrame(bus_rankings)

ranking_df = ranking_df.sort_values(
    by="Total Wait",
    ascending=False
)

st.subheader("Bus Delay Rankings")

st.dataframe(ranking_df)


# ---------------------------------------------------
# OPERATOR ANALYSIS
# ---------------------------------------------------

operator_totals = {}

for row in bus_rankings:

    operator = row["Operator"]

    wait = row["Total Wait"]

    if operator not in operator_totals:
        operator_totals[operator] = 0

    operator_totals[operator] += wait


operators = list(operator_totals.keys())

waits = list(operator_totals.values())

fig, ax = plt.subplots()

ax.bar(
    operators,
    waits
)

ax.set_title("Operator Total Wait Time")

ax.set_xlabel("Operator")

ax.set_ylabel("Total Wait (mins)")

st.subheader("Operator Congestion Comparison")

st.pyplot(fig)


# ---------------------------------------------------
# CHARGER UTILIZATION
# ---------------------------------------------------

stations = list(station_usage.keys())

usage = list(station_usage.values())

fig2, ax2 = plt.subplots()

ax2.bar(
    stations,
    usage
)

ax2.set_title("Charging Station Usage")

ax2.set_xlabel("Station")

ax2.set_ylabel("Charging Sessions")

st.subheader("Charging Station Usage")

st.pyplot(fig2)


# ---------------------------------------------------
# TIMELINE TABLE
# ---------------------------------------------------

st.subheader("Charging Timeline")

timeline_df = pd.DataFrame(timeline_data)

st.dataframe(timeline_df)


# ---------------------------------------------------
# STATION CONGESTION
# ---------------------------------------------------

station_waits = {}

for bus_id, schedule in all_schedules.items():

    for event in schedule:

        station = event["stop"]

        wait = event["wait_time"]

        if station not in station_waits:
            station_waits[station] = 0

        station_waits[station] += wait


heatmap_df = pd.DataFrame([
    {
        "Station": station,
        "Total Wait": wait
    }
    for station, wait in station_waits.items()
])

st.subheader("Station Congestion Analysis")

st.dataframe(heatmap_df)


# ---------------------------------------------------
# BUS SCHEDULES
# ---------------------------------------------------

st.subheader("Detailed Bus Schedules")

for bus in scenario.buses:

    schedule = all_schedules[bus.id]

    bus_wait = 0

    for row in bus_rankings:

        if row["Bus"] == bus.id:
            bus_wait = row["Total Wait"]

    with st.expander(f"🚌 {bus.id} Schedule"):

        info1, info2, info3, info4 = st.columns(4)

        with info1:
            st.metric(
                "Operator",
                bus.operator.upper()
            )

        with info2:
            st.metric(
                "Direction",
                bus.direction
            )

        with info3:
            st.metric(
                "Departure",
                bus.departure_time
            )

        with info4:
            st.metric(
                "Total Wait",
                f"{bus_wait} mins"
            )

        st.markdown("### Route Activity")

        df = pd.DataFrame(schedule)

        df = df.fillna("-")

        st.table(df)


# ---------------------------------------------------
# SUCCESS
# ---------------------------------------------------

st.success(
    "Simulation Completed Successfully"
)
