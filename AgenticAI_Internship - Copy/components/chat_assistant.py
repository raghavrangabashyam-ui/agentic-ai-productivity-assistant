import streamlit as st
from utils.gemini import ask_gemini


def chat_assistant(goal="", plan="", schedule=""):

    # ---------- Session State ----------

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.sidebar.markdown("---")
    st.sidebar.title("🤖 AI Productivity Coach")

    question = st.sidebar.text_input(
        "Ask anything",
        placeholder="Example: What should I do first?",
        key="chat_input"
    )

    if st.sidebar.button("✨ Ask AI", use_container_width=True):

        if question.strip():

            prompt = f"""
You are an expert productivity coach.

Goal:
{goal}

Plan:
{plan}

Schedule:
{schedule}

Question:
{question}

Give practical advice in short bullet points.
"""

            with st.sidebar:

                with st.spinner("Thinking..."):

                    try:

                        answer = ask_gemini(prompt)

                        st.session_state.chat_history.append(
                            ("🧑 You", question)
                        )

                        st.session_state.chat_history.append(
                            ("🤖 AI", answer)
                        )

                    except Exception as e:

                        st.error(e)

    if st.session_state.chat_history:

        st.sidebar.markdown("---")

        st.sidebar.subheader("Conversation")

        for speaker, message in st.session_state.chat_history:

            if speaker == "🧑 You":

                st.sidebar.info(message)

            else:

                st.sidebar.success(message)

    if st.sidebar.button("🗑 Clear Chat", use_container_width=True):

        st.session_state.chat_history = []

        st.rerun()