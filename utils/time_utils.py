from datetime import datetime, timedelta


TIME_FORMAT = "%H:%M"


def add_minutes(time_str, minutes):

    time_obj = datetime.strptime(time_str, TIME_FORMAT)

    updated_time = time_obj + timedelta(minutes=minutes)

    return updated_time.strftime(TIME_FORMAT)

def time_to_minutes(time_str):

    hours, minutes = map(int, time_str.split(":"))

    return hours * 60 + minutes


def max_time(time1, time2):

    if time_to_minutes(time1) > time_to_minutes(time2):
        return time1

    return time2