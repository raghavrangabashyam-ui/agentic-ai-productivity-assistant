from utils.gemini import ask_gemini
from utils.prompts import CRITIC_AGENT_PROMPT


class CriticAgent:

    def review_schedule(self, schedule):

        prompt = (
            CRITIC_AGENT_PROMPT
            + "\n\nDaily Schedule:\n"
            + schedule
        )

        return ask_gemini(prompt)