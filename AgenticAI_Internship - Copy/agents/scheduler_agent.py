import re


class SchedulerAgent:

    def create_schedule(self, plan):

        # Extract tasks from the planner output
        lines = [
            line.strip("-•1234567890. ").strip()
            for line in plan.split("\n")
            if line.strip()
        ]

        # Remove duplicate or empty lines
        tasks = []
        for line in lines:
            if line and line not in tasks:
                tasks.append(line)

        if not tasks:
            return "No schedule could be generated."

        schedule = []

        start_hour = 9

        for task in tasks:

            end_hour = start_hour + 1

            schedule.append(
                f"{start_hour:02d}:00 - {end_hour:02d}:00  |  {task}"
            )

            start_hour += 1

            if start_hour >= 18:
                break

        return "\n".join(schedule)