from components.chat_assistant import chat_assistant
from utils.pdf_export import create_pdf
from utils.calendar_export import export_calendar
from components.timeline import show_timeline
from components.priority_view import show_priority_tasks
import streamlit as st
from utils.parser import extract_tasks
from components.task_tracker import task_tracker
from components.dashboard import dashboard
from agents.orchestrator import Orchestrator

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="✨ Agentic AI Productivity Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# SESSION STATE INIT
# -------------------------------
if "goal" not in st.session_state:
    st.session_state["goal"] = ""
if "plan" not in st.session_state:
    st.session_state["plan"] = ""
if "schedule" not in st.session_state:
    st.session_state["schedule"] = ""
if "insights" not in st.session_state:
    st.session_state["insights"] = ""
if "critique" not in st.session_state:
    st.session_state["critique"] = ""
if "run_errors" not in st.session_state:
    st.session_state["run_errors"] = []
if "history" not in st.session_state:
    st.session_state["history"] = []
if "calendar_file" not in st.session_state:
    st.session_state["calendar_file"] = None
if "run_counter" not in st.session_state:
    st.session_state["run_counter"] = 0

# -------------------------------
# CUSTOM CSS
# -------------------------------
st.markdown("""
<style>
.main {
    background: linear-gradient(180deg, #0B1020 0%, #0E1117 100%);
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}
h1, h2, h3, h4 {
    color: white !important;
}
.stButton > button {
    width: 100%;
    height: 56px;
    border: none;
    border-radius: 16px;
    background: linear-gradient(90deg, #7C3AED, #2563EB);
    color: white;
    font-size: 18px;
    font-weight: 700;
    box-shadow: 0 10px 24px rgba(37, 99, 235, 0.25);
    transition: all 0.25s ease;
}
.stButton > button:hover {
    transform: translateY(-2px) scale(1.01);
    background: linear-gradient(90deg, #2563EB, #7C3AED);
}
textarea {
    border-radius: 16px !important;
}
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827 0%, #0B1020 100%);
    border-right: 1px solid #243042;
}
div[data-testid="metric-container"] {
    background: rgba(26, 29, 36, 0.9);
    border: 1px solid #2D323C;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0px 4px 16px rgba(0,0,0,0.35);
}
.card {
    background: rgba(26, 29, 36, 0.95);
    border: 1px solid #2A3140;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.28);
}
.hero {
    background: linear-gradient(135deg, #4F46E5, #2563EB, #0EA5E9);
    padding: 28px;
    border-radius: 24px;
    color: white;
    box-shadow: 0 10px 28px rgba(37, 99, 235, 0.35);
    margin-bottom: 24px;
}
.badge {
    display: inline-block;
    padding: 8px 14px;
    margin: 4px 6px 4px 0;
    border-radius: 999px;
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.16);
    color: white;
    font-size: 14px;
}
.section-title {
    background: linear-gradient(90deg, #1F2937, #111827);
    border-left: 5px solid #7C3AED;
    padding: 14px 18px;
    border-radius: 14px;
    margin-bottom: 14px;
}
hr {
    border-color: #2E3440;
}
::-webkit-scrollbar {
    width: 8px;
}
::-webkit-scrollbar-thumb {
    background: #4F46E5;
    border-radius: 20px;
}
div[data-testid="stAlert"] {
    border-radius: 14px;
}
small, p, li {
    color: #D1D5DB !important;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# ORCHESTRATOR
# -------------------------------
# Single entry point that owns the Goal -> Plan -> Schedule -> Critic ->
# Insights -> Memory pipeline. See agents/orchestrator.py for details.
orchestrator = Orchestrator()

# -------------------------------
# HELPERS
# -------------------------------
def checkbox_with_unique_key(label, default=False, prefix="checkbox"):
    st.session_state["run_counter"] += 1
    return st.checkbox(label, value=default, key=f"{prefix}_{st.session_state['run_counter']}")

def render_downloads(report, pdf_file, calendar_file, suffix):
    st.download_button(
        "📄 Download Report",
        report,
        file_name="AgenticAI_Report.txt",
        mime="text/plain",
        key=f"download_report_{suffix}"
    )

    with open(pdf_file, "rb") as pdf:
        st.download_button(
            "📕 Download PDF Report",
            pdf,
            file_name="AgenticAI_Report.pdf",
            mime="application/pdf",
            key=f"download_pdf_{suffix}"
        )

    if calendar_file:
        with open(calendar_file, "rb") as file:
            st.download_button(
                "📅 Export to Calendar",
                file,
                file_name="AgenticAI_Schedule.ics",
                mime="text/calendar",
                key=f"export_calendar_{suffix}"
            )

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.markdown("""
# 🧩 Agentic AI
### Productivity Workspace
Your personal multi-agent planning system.
""")
st.sidebar.markdown("---")
st.sidebar.success("✅ System Status: Online")
st.sidebar.markdown("""
## 🤖 Active Agents
- 🎯 Goal Agent
- 🗂️ Planner Agent
- 🕒 Scheduler Agent
- 🧐 Critic Agent
- 🧠 Memory Agent
- 💡 Insights Agent
""")
st.sidebar.markdown("---")

history = orchestrator.memory_agent.get_history()
st.sidebar.metric("Goals Stored", len(history))

if st.sidebar.button("🗑️ Clear History", key="clear_history_button"):
    orchestrator.memory_agent.clear_history()
    st.sidebar.success("History cleared!")
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.info("""
Built using
- Python
- Streamlit
- Gemini AI
- LangChain
""")

# -------------------------------
# TITLE / HERO
# -------------------------------
st.markdown("""
<div class="hero">
    <h1 style="text-align:center; font-size:48px; margin-bottom:8px;">✨ Agentic AI Productivity Assistant</h1>
    <p style="text-align:center; font-size:20px; margin-top:0; opacity:0.95;">
        Plan smarter. Organize faster. Achieve more with multi-agent AI.
    </p>
    <div style="text-align:center; margin-top:18px;">
        <span class="badge">🎯 Goal Analysis</span>
        <span class="badge">🗂️ Task Planning</span>
        <span class="badge">🕒 Scheduling</span>
        <span class="badge">💬 AI Assistant</span>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------------
# FEATURE CARDS
# -------------------------------
st.markdown("""
<div style="display:grid; grid-template-columns:repeat(4,1fr); gap:15px; margin-bottom:30px;">
    <div class="card" style="text-align:center;">
        <h3>🎯</h3>
        <b>Goal Analysis</b><br>
        <small>AI understands your objective</small>
    </div>
    <div class="card" style="text-align:center;">
        <h3>🗂️</h3>
        <b>Task Planning</b><br>
        <small>Creates actionable tasks</small>
    </div>
    <div class="card" style="text-align:center;">
        <h3>🕒</h3>
        <b>Scheduling</b><br>
        <small>Builds a daily timeline</small>
    </div>
    <div class="card" style="text-align:center;">
        <h3>💬</h3>
        <b>AI Assistant</b><br>
        <small>Ask questions anytime</small>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------------
# INPUT
# -------------------------------
user_goal = st.text_area(
    "📝 Enter Your Goal",
    height=180,
    placeholder="Example:\nI have an internship presentation tomorrow, a Python assignment due this week, and an exam next Monday."
)

# Example checkbox with a safe unique key if needed
show_advanced = checkbox_with_unique_key("⚙️ Show advanced options", default=False, prefix="checkbox")

if show_advanced:
    st.info("Advanced mode is enabled.")

# -------------------------------
# RUN BUTTON
# -------------------------------
if st.button("🚀 Run Agentic AI", key="run_agentic_ai_button"):
    if user_goal.strip() == "":
        st.warning("⚠️ Please enter a goal.")
        st.stop()

    progress = st.progress(0)
    status = st.empty()

    STEP_LABELS = {
        "goal": ("🎯 Goal Agent is analyzing your goal...", "✅ Goal Agent finished"),
        "plan": ("🗂️ Planner Agent is creating tasks...", "✅ Planner Agent finished"),
        "schedule": ("🕒 Scheduler Agent is creating schedule...", "✅ Scheduler Agent finished"),
        "critic": ("🧐 Critic Agent is reviewing the schedule...", "✅ Critic Agent finished"),
        "insights": ("💡 Insights Agent is analyzing productivity...", "✨ All agents completed successfully!"),
    }

    def on_step(step, step_status, pct):
        running_label, done_label = STEP_LABELS[step]
        progress.progress(pct)
        status.info(running_label) if step_status == "running" else status.success(done_label)

    # Single call: the Orchestrator runs Goal -> Plan -> Schedule ->
    # Critic -> Insights -> Memory and reports progress via on_step.
    result = orchestrator.run(user_goal, on_step=on_step)

    calendar_file = export_calendar(result["goal"])
    pdf_file = create_pdf(
        result["goal"], result["plan"], result["schedule"], result["insights"]
    )

    if result["errors"]:
        for err in result["errors"]:
            st.warning(f"⚠️ {err}")

    # Save everything to session_state, then rerun so the single
    # "DISPLAY SAVED RESULTS" section below renders it exactly once.
    st.session_state["goal"] = result["goal"]
    st.session_state["plan"] = result["plan"]
    st.session_state["schedule"] = result["schedule"]
    st.session_state["insights"] = result["insights"]
    st.session_state["critique"] = result["critique"]
    st.session_state["run_errors"] = result["errors"]
    st.session_state["history"] = result["history"]
    st.session_state["calendar_file"] = calendar_file

    st.rerun()

# -------------------------------
# DISPLAY SAVED RESULTS
# -------------------------------
if (
    st.session_state["goal"]
    and st.session_state["plan"]
    and st.session_state["schedule"]
    and st.session_state["insights"]
):
    goal = st.session_state["goal"]
    plan = st.session_state["plan"]
    schedule = st.session_state["schedule"]
    insights = st.session_state["insights"]
    history = st.session_state.get("history", [])
    calendar_file = st.session_state.get("calendar_file")

    dashboard(insights, len(history))
    st.success("✨ Your AI plan is ready!")

    report = f"""
AGENTIC AI PRODUCTIVITY REPORT
===========================================
GOAL ANALYSIS
{goal}
===========================================
TASK PLAN
{plan}
===========================================
DAILY SCHEDULE
{schedule}
===========================================
AI INSIGHTS
{insights}
Generated using Agentic AI Productivity Assistant.
"""

    pdf_file = create_pdf(goal, plan, schedule, insights)
    render_downloads(report, pdf_file, calendar_file, "saved")

    st.divider()
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="section-title"><h3 style="margin:0;color:white;">🎯 Goal Analysis</h3></div>
        """, unsafe_allow_html=True)
        st.markdown(f"<div class='card'>{goal}</div>", unsafe_allow_html=True)

        st.divider()

        st.markdown("""
        <div class="section-title"><h3 style="margin:0;color:white;">🗂️ Task Plan</h3></div>
        """, unsafe_allow_html=True)
        st.markdown(f"<div class='card'>{plan}</div>", unsafe_allow_html=True)
        show_priority_tasks(plan)
        tasks = extract_tasks(plan)
        task_tracker(tasks)

    with col2:
        st.markdown("""
        <div class="section-title"><h3 style="margin:0;color:white;">🕒 Daily Schedule</h3></div>
        """, unsafe_allow_html=True)
        show_timeline(schedule)

        with st.expander("👀 Show Original Schedule"):
            st.markdown(schedule)

        st.divider()

        st.markdown("""
        <div class="section-title"><h3 style="margin:0;color:white;">💡 AI Insights</h3></div>
        """, unsafe_allow_html=True)
        st.markdown(f"<div class='card'>{insights}</div>", unsafe_allow_html=True)

        critique = st.session_state.get("critique", "")
        if critique:
            st.divider()
            st.markdown("""
            <div class="section-title"><h3 style="margin:0;color:white;">🧐 Critic Agent Review</h3></div>
            """, unsafe_allow_html=True)
            st.markdown(f"<div class='card'>{critique}</div>", unsafe_allow_html=True)

        st.divider()
        st.subheader("🕰️ Recent Goals")
        if history:
            for item in reversed(history[-5:]):
                st.markdown(f"• {item}")
        else:
            st.info("No previous goals.")

chat_assistant(
    st.session_state.get("goal", ""),
    st.session_state.get("plan", ""),
    st.session_state.get("schedule", "")
)

st.markdown("""
<div style="text-align:center; padding:20px; color:#9CA3AF; font-size:15px;">
    ✨ <b>Agentic AI Productivity Assistant</b><br>
    Built with ❤️ using Python, Streamlit, and Gemini AI
</div>
""", unsafe_allow_html=True)