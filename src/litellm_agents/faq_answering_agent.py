import litellm

faq_answering_agent_system_prompt = """
Given the user's input as well as plan from the supervisor and retreived info
You need to answer user's question
"""

def faq_answering_agent(user_input, plan):
    retrieved_info = """You can reset your password by contacting support@alhena.com"""
    
    prompt = f"""
    user_input: {user_input}
    plan: {plan}
    retrieved_info: {retrieved_info}
    """

    
    response = litellm.completion(
        model = "openai/gpt-4.1-mini",
        messages = [
            {"role": "system", "content":faq_answering_agent_system_prompt},
            {"role": "system", "content":prompt},
        ]
    )

    ai_response = response.choices[0].message.content
    return ai_response