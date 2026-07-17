from agents.goal_agent import GoalAgent
from agents.planner_agent import PlannerAgent
from agents.scheduler_agent import SchedulerAgent
from agents.critic_agent import CriticAgent
from agents.memory_agent import MemoryAgent
from agents.insights_agent import InsightsAgent


class Orchestrator:
    """
    Coordinates the multi-agent pipeline in one place:

        Goal Agent -> Planner Agent -> Scheduler Agent
                    -> Critic Agent (reviews the schedule)
                    -> Insights Agent -> Memory Agent
    """

    def __init__(self):
        self.goal_agent = GoalAgent()
        self.planner_agent = PlannerAgent()
        self.scheduler_agent = SchedulerAgent()
        self.critic_agent = CriticAgent()
        self.memory_agent = MemoryAgent()
        self.insights_agent = InsightsAgent()

    def run(self, user_goal: str, on_step=None) -> dict:
        """
        Run the full pipeline for a single user goal.

        on_step: optional callback on_step(step, status, pct)
                 step in {"goal","plan","schedule","critic","insights"}
                 status in {"running","done"}, pct is 0-100.
        """
        result = {
            "goal": "",
            "plan": "",
            "schedule": "",
            "critique": "",
            "insights": "",
            "history": [],
            "errors": [],
        }

        def notify(step, status, pct):
            if on_step:
                on_step(step, status, pct)

        # ---- Goal Agent ----
        notify("goal", "running", 10)
        try:
            result["goal"] = self.goal_agent.analyze_goal(user_goal)
            self.memory_agent.save_goal(user_goal)
        except Exception as e:
            result["errors"].append(f"Goal Agent failed: {e}")
            result["goal"] = "⚠️ Goal analysis unavailable."
        notify("goal", "done", 25)

        # ---- Planner Agent ----
        notify("plan", "running", 35)
        try:
            result["plan"] = self.planner_agent.create_plan(result["goal"])
        except Exception as e:
            result["errors"].append(f"Planner Agent failed: {e}")
            result["plan"] = "⚠️ Plan unavailable."
        notify("plan", "done", 55)

        # ---- Scheduler Agent ----
        notify("schedule", "running", 65)
        try:
            result["schedule"] = self.scheduler_agent.create_schedule(result["plan"])
        except Exception as e:
            result["errors"].append(f"Scheduler Agent failed: {e}")
            result["schedule"] = "⚠️ Schedule unavailable."
        notify("schedule", "done", 75)

        # ---- Critic Agent (reviews the schedule) ----
        notify("critic", "running", 80)
        try:
            result["critique"] = self.critic_agent.review_schedule(result["schedule"])
        except Exception as e:
            result["errors"].append(f"Critic Agent failed: {e}")
            result["critique"] = ""
        notify("critic", "done", 88)

        # ---- Insights Agent ----
        notify("insights", "running", 92)
        try:
            result["insights"] = self.insights_agent.generate(
                result["goal"], result["plan"], result["schedule"]
            )
        except Exception as e:
            result["errors"].append(f"Insights Agent failed: {e}")
            result["insights"] = "⚠️ Insights unavailable."
        notify("insights", "done", 100)

        result["history"] = self.memory_agent.get_history()

        return result