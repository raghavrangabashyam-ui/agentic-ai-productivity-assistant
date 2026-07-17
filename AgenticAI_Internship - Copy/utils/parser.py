import re


def extract_tasks(plan):

    tasks = []

    lines = plan.splitlines()

    for line in lines:

        line = line.strip()

        if re.match(r"^\d+\.", line):

            task = re.sub(r"^\d+\.\s*", "", line)

            tasks.append(task)

    return tasks