from utils.gemini import ask_gemini
from utils.prompts import PLANNER_AGENT_PROMPT


class PlannerAgent:

    def create_plan(self, goal):

        prompt = (
            PLANNER_AGENT_PROMPT
            + "\n\nUser Goal:\n"
            + goal
        )

        return ask_gemini(prompt)