import json
import os


class MemoryAgent:

    def __init__(self):

        self.file_path = "memory/tasks.json"

        if not os.path.exists(self.file_path):

            with open(self.file_path, "w") as file:
                json.dump([], file)

    def save_goal(self, goal):

        history = self.get_history()

        # Prevent duplicate consecutive entries
        if len(history) == 0 or history[-1] != goal:

            history.append(goal)

            with open(self.file_path, "w") as file:
                json.dump(history, file, indent=4)

    def get_history(self):

        try:

            with open(self.file_path, "r") as file:
                return json.load(file)

        except:

            return []

    def clear_history(self):

        with open(self.file_path, "w") as file:
            json.dump([], file, indent=4)