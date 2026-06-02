# EV Bus Charging Scheduler

## Overview

The EV Bus Charging Scheduler is a simulation dashboard designed to model electric bus charging coordination across multiple charging stations under varying operational conditions.

The system simulates:

* EV bus movement
* charging station allocation
* congestion handling
* charger contention
* operator fairness
* scheduling optimization

The project provides multiple operational scenarios to analyze how charger demand affects wait times, utilization, and overall system efficiency.

---

# Features

* Multiple simulation scenarios
* Smart charger allocation
* Fairness-aware scheduling
* Congestion analysis
* Charging timeline visualization
* Operator wait-time comparison
* Bus delay rankings
* Interactive Streamlit dashboard

---

# Scenarios

## Scenario 1 — Even Spacing

Balanced bus departures with moderate load distribution.

## Scenario 2 — Bunched Start

Clustered departures causing early charging congestion.

## Scenario 3 — Asymmetric Load

Uneven directional demand creating charger imbalance.

## Scenario 4 — Operator-Heavy

One operator dominates fleet usage to test fairness handling.

## Scenario 5 — Worst Case Convergence

Extreme simultaneous charger contention scenario.

---

# Tech Stack

* Python
* Streamlit
* Pandas
* Matplotlib

---

# Project Structure

```text
bus-charging-scheduler/
│
├── app.py
├── requirements.txt
├── README.md
│
├── engine/
│   └── scheduler.py
│
├── models/
│   ├── bus.py
│   ├── route.py
│   ├── stop.py
│   └── scenario.py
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
│
└── assets/
    └── screenshots/
```

---

# Installation

Clone the repository:

```bash
git clone <your-repo-url>
cd bus-charging-scheduler
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

# Dashboard Analytics

The dashboard provides:

* Charger utilization overview
* Charging timelines
* Congestion analysis
* Operator comparison charts
* Bus delay rankings
* Detailed route schedules

---

# Future Improvements

* Real-time simulation playback
* Predictive congestion handling
* Dynamic rerouting
* Battery degradation modeling
* Interactive map visualization
* AI-based charging optimization

---

# Author

Developed as an EV fleet scheduling and congestion analysis simulation project using Streamlit and Python.
