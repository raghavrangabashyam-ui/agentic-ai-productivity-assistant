# 🤖 Agentic AI Productivity Assistant

A modern AI-powered productivity application built with **Python**, **Streamlit**, **Gemini AI**, and **LangChain**.

The application uses a **multi-agent architecture** to transform a user's goal into an actionable plan, generate a daily schedule, provide productivity insights, and export the results as a PDF report or calendar file.

---

# 🚀 Features

## 🎯 Goal Analysis Agent
- Understands the user's objective
- Identifies the primary goal
- Breaks down complex requests

---

## 📋 Planner Agent
- Generates a structured task list
- Assigns priorities to tasks
- Creates practical action steps

---

## 📅 Scheduler Agent
- Converts the task list into a daily schedule
- Organizes work into time blocks
- Creates a calendar (.ics) export

---

## 📊 Insights Agent
Provides:

- Productivity Score
- Estimated Workload
- Urgency Level
- Productivity Tips
- Risk Analysis
- Motivation

---

## 💾 Memory Agent
- Stores previous goals
- Displays recent history
- Allows clearing saved history

---

## 💬 AI Productivity Coach
Ask questions about:

- Your goal
- Task plan
- Daily schedule

The AI assistant provides personalized productivity advice using Gemini AI.

---

## 📄 Export Options

Generate:

- Text Report
- PDF Report
- Calendar (.ics)

---

# 🖥 User Interface

The application includes:

- Modern Dark Theme
- Responsive Dashboard
- Interactive Task Tracker
- Timeline View
- AI Dashboard
- Sidebar Navigation
- Welcome Banner

---

# 🛠 Tech Stack

- Python
- Streamlit
- Google Gemini API
- LangChain
- HTML/CSS
- JSON

---

# 📂 Project Structure

```
Agentic-AI/
│
├── agents/
│   ├── goal_agent.py
│   ├── planner_agent.py
│   ├── scheduler_agent.py
│   ├── insights_agent.py
│   └── memory_agent.py
│
├── components/
│   ├── dashboard.py
│   ├── task_tracker.py
│   ├── timeline.py
│   ├── chat_assistant.py
│   └── priority_view.py
│
├── utils/
│   ├── gemini.py
│   ├── parser.py
│   ├── prompts.py
│   ├── pdf_export.py
│   └── calendar_export.py
│
├── memory/
│   └── tasks.json
│
├── app.py
├── requirements.txt
└── README.md
```

---

# ⚙ Installation

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

Run the application

```bash
streamlit run app.py
```

---

# 📸 Application Workflow

1. Enter a goal.
2. Goal Agent analyzes the objective.
3. Planner Agent creates a task plan.
4. Scheduler Agent builds a timeline.
5. Insights Agent generates productivity metrics.
6. Memory Agent stores the goal.
7. AI Assistant answers questions.
8. Export the plan as PDF or Calendar.

---

# 📷 Screenshots

Add screenshots here:

- Home Screen
- Dashboard
- Timeline
- Task Tracker
- AI Assistant
- PDF Export

---

# 🔮 Future Improvements

- User Authentication
- Cloud Database
- Google Calendar Integration
- Email Notifications
- Mobile Responsive Design
- Team Collaboration
- Drag-and-Drop Task Scheduling
- Voice Assistant Support

---

# 👨‍💻 Author

**Raghav Rangabashyam**

Built using Python, Streamlit, LangChain, and Google Gemini AI.

---

# 📜 License

This project is intended for educational and portfolio purposes.