from utils.time_utils import add_minutes


def simulate_route(route, departure_time):

    timeline = []

    current_time = departure_time

    timeline.append({
        "stop": route.stops[0].id,
        "arrival_time": current_time
    })

    for index, segment in enumerate(route.segments):

        travel_minutes = segment.distance_km

        current_time = add_minutes(
            current_time,
            travel_minutes
        )

        next_stop = route.stops[index + 1]

        timeline.append({
            "stop": next_stop.id,
            "arrival_time": current_time
        })

    return timeline