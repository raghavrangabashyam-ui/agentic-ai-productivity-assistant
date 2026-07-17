from utils.gemini import ask_gemini
from utils.prompts import GOAL_AGENT_PROMPT


class GoalAgent:

    def analyze_goal(self, user_input: str):

        prompt = GOAL_AGENT_PROMPT + "\n\nUser Request:\n" + user_input

        return ask_gemini(prompt)