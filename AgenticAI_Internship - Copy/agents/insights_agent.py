import re


class InsightsAgent:

    def generate(self, goal, plan, schedule):

        # ---------------- Productivity Score ----------------

        task_count = len(
            [line for line in plan.split("\n") if line.strip()]
        )

        productivity = min(100, 60 + task_count * 5)

        # ---------------- Workload ----------------

        workload_hours = max(1, task_count)

        # ---------------- Urgency ----------------

        text = (goal + " " + plan).lower()

        high_keywords = [
            "today",
            "tomorrow",
            "urgent",
            "exam",
            "deadline",
            "presentation",
            "submission",
        ]

        medium_keywords = [
            "week",
            "assignment",
            "project",
            "meeting",
        ]

        if any(word in text for word in high_keywords):
            urgency = "High"

        elif any(word in text for word in medium_keywords):
            urgency = "Medium"

        else:
            urgency = "Low"

        # ---------------- Tips ----------------

        tips = []

        if workload_hours >= 6:
            tips.append(
                "Break your work into smaller focused sessions."
            )

        else:
            tips.append(
                "Stay focused and avoid multitasking."
            )

        tips.append(
            "Complete high-priority tasks first."
        )

        tips.append(
            "Take a short 5-10 minute break every hour."
        )

        # ---------------- Risks ----------------

        risks = [
            "Leaving difficult tasks until the end.",
            "Getting distracted by your phone.",
            "Not taking enough breaks."
        ]

        # ---------------- Motivation ----------------

        motivation = (
            "Small consistent progress beats last-minute pressure. 🚀"
        )

        return f"""
Productivity Score: {productivity}/100
Urgency: {urgency}
Estimated Workload: {workload_hours} hours

Tips:
- {tips[0]}
- {tips[1]}
- {tips[2]}

Risks:
- {risks[0]}
- {risks[1]}
- {risks[2]}

Motivation:
{motivation}
"""