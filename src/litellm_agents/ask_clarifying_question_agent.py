import litellm

ask_clarifying_question_system_prompt = """
Given the user's input as well as plan from the supervisor
You need to ask clarifying question(s to the user
"""

def ask_clarifying_question_system_agent(user_input, plan):
    prompt = f"""
    user_input: {user_input}
    plan: {plan}
    """

    
    response = litellm.completion(
        model = "openai/gpt-4.1-mini",
        messages = [
            {"role": "system", "content":ask_clarifying_question_system_prompt},
            {"role": "system", "content":prompt},
        ]
    )

    ai_response = response.choices[0].message.content
    return ai_response