from src.litellm_agents.supervisor_agent import supervisor_agent

messages = []


while True:
    user_input = input("U: ")

    messages.append({"role": "user", "content": user_input})

    result = supervisor_agent(message_history=messages, user_input=user_input)

    print(result)
