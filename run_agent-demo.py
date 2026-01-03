from bot.agent import RootAgent

agent = RootAgent()

print("✅ Agent ready.")

while True:
    msg = input("Message (exit to quit): ")
    if msg.lower() == "exit":
        break

    result = agent.analyze(msg)
    print(result)
