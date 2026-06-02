from utils.time_utils import (
    add_minutes,
    max_time,
    time_to_minutes
)

from utils.route_utils import reverse_route


# ---------------------------------------------------
# FIND BEST AVAILABLE CHARGER
# ---------------------------------------------------

def find_best_charger(
    charger_state,
    operator,
    operator_waits,
    weights
):

    best_station = None

    best_score = None

    operator_weight = weights.operator

    for station, free_time in charger_state.items():

        free_minutes = time_to_minutes(
            free_time
        )

        operator_penalty = (
            operator_waits.get(operator, 0)
            * operator_weight
        )

        score = (
            free_minutes
            + operator_penalty
        )

        if (
            best_score is None
            or score < best_score
        ):

            best_score = score

            best_station = station

    return best_station


# ---------------------------------------------------
# GENERATE BUS SCHEDULE
# ---------------------------------------------------

def generate_schedule(
    scenario,
    bus,
    charger_state,
    operator_waits
):

    battery_range = (
        scenario.global_constraints
        .battery_range_km
    )

    charging_time = (
        scenario.global_constraints
        .charging_time_min
    )

    remaining_battery = battery_range

    current_time = bus.departure_time

    total_wait = 0

    schedule = []

    weights = scenario.weights

    route = scenario.route

    if bus.direction == "reverse":

        route = reverse_route(route)

    current_stop = route.stops[0]

    schedule.append({
        "stop": current_stop.id,
        "time": current_time,
        "action": "start",
        "wait_time": 0
    })


    # ---------------------------------------------------
    # ROUTE LOOP
    # ---------------------------------------------------

    for index, segment in enumerate(
        route.segments
    ):

        distance = segment.distance_km

        next_stop = route.stops[
            index + 1
        ]


        # ---------------------------------------------------
        # NEED CHARGING?
        # ---------------------------------------------------

        if remaining_battery < distance:

            best_station = find_best_charger(
                charger_state,
                bus.operator,
                operator_waits,
                weights
            )

            charger_free_time = (
                charger_state[
                    best_station
                ]
            )

            charging_start_time = max_time(
                current_time,
                charger_free_time
            )

            wait_time = (
                time_to_minutes(
                    charging_start_time
                )
                -
                time_to_minutes(
                    current_time
                )
            )

            total_wait += wait_time


            # ---------------------------------------------------
            # OPERATOR FAIRNESS TRACKING
            # ---------------------------------------------------

            if (
                bus.operator
                not in operator_waits
            ):

                operator_waits[
                    bus.operator
                ] = 0

            operator_waits[
                bus.operator
            ] += wait_time


            charging_end_time = add_minutes(
                charging_start_time,
                charging_time
            )

            charger_state[
                best_station
            ] = charging_end_time

            current_time = charging_end_time

            remaining_battery = battery_range


            # ---------------------------------------------------
            # CHARGE EVENTS
            # ---------------------------------------------------

            schedule.append({
                "stop": current_stop.id,
                "time": charging_start_time,
                "action": "charge_start",
                "wait_time": wait_time,
                "selected_charger": best_station
            })

            schedule.append({
                "stop": current_stop.id,
                "time": charging_end_time,
                "action": "charge_end",
                "wait_time": wait_time,
                "selected_charger": best_station
            })


        # ---------------------------------------------------
        # TRAVEL
        # ---------------------------------------------------

        current_time = add_minutes(
            current_time,
            distance
        )

        remaining_battery -= distance

        schedule.append({
            "stop": next_stop.id,
            "time": current_time,
            "action": "arrive",
            "wait_time": 0
        })

        current_stop = next_stop


    return {
        "schedule": schedule,
        "total_wait": total_wait
    }