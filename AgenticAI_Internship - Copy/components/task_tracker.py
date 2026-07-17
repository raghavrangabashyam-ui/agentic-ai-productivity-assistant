import streamlit as st


def task_tracker(tasks):

    st.subheader("✅ Interactive Task Tracker")

    if not tasks:
        st.info("No tasks available.")
        return

    completed = 0

    for i, task in enumerate(tasks):

        key = f"task_{i}_{abs(hash(task))}"

        checked = st.checkbox(
            task,
            key=key
        )

        if checked:
            completed += 1

    progress = completed / len(tasks)

    st.progress(progress)

    st.write(
        f"### Progress: {completed}/{len(tasks)} tasks completed ({progress*100:.0f}%)"
    )