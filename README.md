# 🚌 EV Bus Charging Scheduler

A smart electric bus charging coordination simulator built using Python and Streamlit.

This project models how electric buses move across transit routes, consume battery, wait for chargers, and compete for limited charging infrastructure under multiple operational scenarios.

---

# 🚀 Live Demo

Add your deployed Streamlit link here:

```bash
https://ev-bus-charging.streamlit.app
```

---

# ✨ Features

* Multi-bus EV scheduling simulation
* Charger contention management
* Fairness-aware operator scheduling
* Route visualization dashboard
* Charging timeline analytics
* Station congestion analysis
* Operator wait-time comparison
* Multi-scenario simulation engine
* Interactive Streamlit UI

---

# 🧠 Problem Statement

As public transport systems transition toward electric mobility, charging infrastructure becomes a major operational bottleneck.

This project simulates:

* buses traveling along routes
* battery depletion
* charging station allocation
* charger congestion
* operational delays
* fairness across multiple operators

The scheduler dynamically assigns chargers based on availability and operator wait conditions.

---

# 🏗️ System Architecture

## Core Modules

### `app.py`

Main Streamlit dashboard UI.

### `engine/scheduler.py`

Core scheduling engine responsible for:

* battery tracking
* charger assignment
* charging wait calculations
* event scheduling

### `utils/loader.py`

Loads scenario configuration files.

### `utils/time_utils.py`

Time conversion and manipulation helpers.

### `utils/route_utils.py`

Route direction and reverse-route utilities.

### `scenarios/`

Contains multiple transit simulation scenarios.

---

# 📊 Simulation Scenarios

| Scenario   | Description                   |
| ---------- | ----------------------------- |
| Scenario 1 | Even bus spacing              |
| Scenario 2 | Bunched departures            |
| Scenario 3 | Asymmetric route load         |
| Scenario 4 | Operator-heavy traffic        |
| Scenario 5 | Worst-case charger congestion |

---

# ⚙️ Technologies Used

* Python
* Streamlit
* Pandas
* Matplotlib
* Plotly

---

# 📈 Dashboard Analytics

The application provides:

* Live charger utilization
* Charging timelines
* Bus delay rankings
* Station congestion metrics
* Operator wait-time analysis
* Route activity tracking

---

# 🧮 Scheduling Logic

The scheduler evaluates:

* charger availability time
* bus battery range
* operator congestion penalties
* charging duration
* travel distance

The best charger is selected dynamically using weighted scheduling logic.

---

# ▶️ Run Locally

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/bus-charging-scheduler.git
```

## Enter Project

```bash
cd bus-charging-scheduler
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Streamlit App

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```bash
bus-charging-scheduler/
│
├── app.py
├── requirements.txt
├── README.md
│
├── engine/
│   └── scheduler.py
│
├── scenarios/
│   ├── scenario_1.json
│   ├── scenario_2.json
│   ├── scenario_3.json
│   ├── scenario_4.json
│   └── scenario_5.json
│
├── utils/
│   ├── loader.py
│   ├── route_utils.py
│   └── time_utils.py
```

---

# 🔮 Future Improvements

* Real-time charger animation
* AI-based charging prediction
* GTFS transit integration
* Multi-depot optimization
* Battery degradation simulation
* Advanced scheduling algorithms
* Exportable reports

---

# 👨‍💻 Author

Developed as a transit electrification and scheduling simulation project using Python and Streamlit.
