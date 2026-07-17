from ics import Calendar, Event
from datetime import datetime


def export_calendar(goal):

    calendar = Calendar()

    event = Event()

    event.name = "Agentic AI Goal"

    event.description = goal

    event.begin = datetime.now()

    event.duration = {"hours": 1}

    calendar.events.add(event)

    with open("AgenticAI_Schedule.ics", "w") as file:
        file.writelines(calendar)

    return "AgenticAI_Schedule.ics"