from agents.orchestrator import Orchestrator

orchestrator = Orchestrator()

print("=" * 60)
print("🤖 Agentic AI Productivity Assistant")
print("=" * 60)

user_goal = input("\nEnter your goal:\n> ")


def on_step(step, status, pct):
    labels = {
        "goal": "🎯 Goal Agent",
        "plan": "🗂️ Planner Agent",
        "schedule": "🕒 Scheduler Agent",
        "critic": "🧐 Critic Agent",
        "insights": "💡 Insights Agent",
    }
    if status == "running":
        print(f"\n{labels[step]}...\n")


result = orchestrator.run(user_goal, on_step=on_step)

print(result["goal"])

print("\n📚 Previous Goals\n")
for i, item in enumerate(result["history"], start=1):
    print(f"{i}. {item}\n")

print("\n📋 Task Plan\n")
print(result["plan"])

print("\n📅 Daily Schedule\n")
print(result["schedule"])

print("\n🧐 Critic Review\n")
print(result["critique"])

print("\n💡 Insights\n")
print(result["insights"])

if result["errors"]:
    print("\n⚠️ Some agents reported errors:\n")
    for err in result["errors"]:
        print(f"- {err}")