import streamlit as st
import re


def show_timeline(schedule):

    st.markdown("## 📅 Daily Timeline")

    if not schedule.strip():
        st.info("No schedule available.")
        return

    lines = schedule.splitlines()

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Match lines like:
        # 09:00 - 10:00 | Complete Assignment
        match = re.match(
            r"(\d{2}:\d{2}\s*-\s*\d{2}:\d{2})\s*\|\s*(.*)",
            line
        )

        if match:

            time = match.group(1)
            task = match.group(2)

            st.markdown(f"""
<div style="
background:#1A1D24;
padding:18px;
border-radius:16px;
margin-bottom:15px;
border-left:6px solid #4F46E5;
box-shadow:0px 4px 12px rgba(0,0,0,0.25);
">

<h4 style="margin:0;color:#60A5FA;">🕒 {time}</h4>

<p style="
margin-top:10px;
font-size:17px;
color:white;
">
📌 {task}
</p>

</div>
""", unsafe_allow_html=True)

        else:

            st.markdown(f"""
<div style="
background:#22252E;
padding:15px;
border-radius:12px;
margin-bottom:12px;
">

{line}

</div>
""", unsafe_allow_html=True)