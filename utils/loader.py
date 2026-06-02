import json

from engine.models import (
    Stop,
    Segment,
    Bus,
    Route,
    Weights,
    GlobalConstraints,
    Scenario
)


def load_scenario(file_path):

    with open(file_path, "r") as file:
        data = json.load(file)

    stops = [
        Stop(
            id=stop["id"],
            type=stop["type"],
            chargers=stop.get("chargers", 0)
        )
        for stop in data["route"]["stops"]
    ]

    segments = [
        Segment(
            from_stop=segment["from"],
            to_stop=segment["to"],
            distance_km=segment["distance_km"]
        )
        for segment in data["route"]["segments"]
    ]

    buses = [
        Bus(
            id=bus["id"],
            operator=bus["operator"],
            direction=bus["direction"],
            departure_time=bus["departure_time"]
        )
        for bus in data["buses"]
    ]

    route = Route(
        stops=stops,
        segments=segments
    )

    weights = Weights(
        individual=data["weights"]["individual"],
        operator=data["weights"]["operator"],
        overall=data["weights"]["overall"]
    )

    constraints = GlobalConstraints(
        battery_range_km=data["global_constraints"]["battery_range_km"],
        charging_time_min=data["global_constraints"]["charging_time_min"],
        speed_kmph=data["global_constraints"]["speed_kmph"]
    )

    scenario = Scenario(
        scenario_name=data["scenario_name"],
        global_constraints=constraints,
        weights=weights,
        route=route,
        buses=buses
    )

    return scenario