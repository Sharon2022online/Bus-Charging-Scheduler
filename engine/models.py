from dataclasses import dataclass
from typing import List


@dataclass
class Stop:
    id: str
    type: str
    chargers: int = 0


@dataclass
class Segment:
    from_stop: str
    to_stop: str
    distance_km: int


@dataclass
class Bus:
    id: str
    operator: str
    direction: str
    departure_time: str


@dataclass
class Route:
    stops: List[Stop]
    segments: List[Segment]


@dataclass
class Weights:
    individual: float
    operator: float
    overall: float


@dataclass
class GlobalConstraints:
    battery_range_km: int
    charging_time_min: int
    speed_kmph: int


@dataclass
class Scenario:
    scenario_name: str
    global_constraints: GlobalConstraints
    weights: Weights
    route: Route
    buses: List[Bus]