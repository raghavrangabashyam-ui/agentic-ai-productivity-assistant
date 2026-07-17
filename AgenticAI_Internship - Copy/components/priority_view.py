import streamlit as st


def show_priority_tasks(plan):

    st.subheader("🚨 Priority Tasks")

    lines = plan.splitlines()

    current_task = ""

    for line in lines:

        line = line.strip()

        if line.startswith(tuple(str(i) for i in range(1, 20))):

            current_task = line

        elif "Priority" in line:

            priority = line.lower()

            if "high" in priority:
                st.error(f"🔴 {current_task}")

            elif "medium" in priority:
                st.warning(f"🟡 {current_task}")

            elif "low" in priority:
                st.success(f"🟢 {current_task}")