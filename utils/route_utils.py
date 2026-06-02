from engine.models import Route, Segment


def reverse_route(route):

    reversed_stops = list(reversed(route.stops))

    reversed_segments = []

    for segment in reversed(route.segments):

        reversed_segments.append(
            Segment(
                from_stop=segment.to_stop,
                to_stop=segment.from_stop,
                distance_km=segment.distance_km
            )
        )

    return Route(
        stops=reversed_stops,
        segments=reversed_segments
    )