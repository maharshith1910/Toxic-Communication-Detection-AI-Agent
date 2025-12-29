from bot.agent import RootAgent

root_agent = RootAgent()

root_agent.process_message("Manager", "Employee", "You never do your job properly")
root_agent.process_message("Manager", "Employee", "This is unacceptable behavior")
root_agent.process_message("Manager", "Employee", "Fix this immediately")

result = root_agent.finalize_decision()

print("\n--- ROOT AGENT OUTPUT ---")
for k, v in result.items():
    print(f"{k}: {v}")
