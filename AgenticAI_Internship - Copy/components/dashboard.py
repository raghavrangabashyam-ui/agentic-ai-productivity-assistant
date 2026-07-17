import streamlit as st
import re


def dashboard(insights, history_count):

    # ---------------- Extract Data ----------------

    score = "0"
    urgency = "Medium"
    workload = "0 hrs"

    score_match = re.search(r"(\d+)\s*/\s*100", insights)
    if score_match:
        score = score_match.group(1)

    urgency_match = re.search(
        r"Urgency.*?(High|Medium|Low)",
        insights,
        re.IGNORECASE | re.DOTALL,
    )

    if urgency_match:
        urgency = urgency_match.group(1).title()

    workload_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(hours|hrs|hour)",
        insights,
        re.IGNORECASE,
    )

    if workload_match:
        workload = workload_match.group(1) + " hrs"

    # ---------------- Dashboard ----------------

    st.markdown("## 📊 AI Productivity Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("📈 Productivity", score + "%")

        try:
            st.progress(int(score))
        except:
            st.progress(0)

    with c2:
        if urgency == "High":
            st.error("🔴 High")

        elif urgency == "Medium":
            st.warning("🟡 Medium")

        else:
            st.success("🟢 Low")

    with c3:
        st.metric("⏳ Estimated Workload", workload)

    with c4:
        st.metric("🎯 Goals Stored", history_count)

    st.divider()