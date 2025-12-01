import litellm
from .ask_clarifying_question_agent import ask_clarifying_question_system_agent
from .faq_answering_agent import faq_answering_agent
import copy
import json

supervisor_agent_system_prompt = """
You are a planner agent.

You have access to three agents:
1. order_status_agent
2. ask_clarifying_agent
3. faq_answering_agent

You need email_id and order_id to be able to call order_status_agent

Example:
i have a problem
use: ask_clarifying_agent

Example
how do i reset my password
use: faq_answering_agent

"""

def order_status_agent_tool(email_id: str, order_id: str):
        """Given email_id and order_id you call an api to fetch user's order details

        Parameters
        ----------
        email_id : str
            email_id of the user
        order_id : str
            order_id for which we need to fetch the details

        Returns
        -------
        str
            a json containing order details
        """
        return {
            "name": "some product",
            "color": "black",
            "size": "xl"
        }

def ask_clarifying_question_agent_tool(user_input: str, plan: str):
        """Given the plan and user input you need to ask proper calrifying question

        Parameters
        ----------
        user_input : str
            user's question
        plan : str
            plan given by planner agent

        Returns
        -------
        str
            a json containing order details
        """
        return ask_clarifying_question_system_agent(user_input, plan)

def faq_answering_agent_tool(user_input: str, plan: str):
        """Given user's query you need to answer question based

        Parameters
        ----------
        user_input : str
            user's question
        plan : str
            plan given by planner agent

        Returns
        -------
        str
            a json containing order details
        """
        return faq_answering_agent(user_input, plan)
    

available_functions = {
    "order_status_agent_tool": order_status_agent_tool,
    "ask_clarifying_question_agent_tool": ask_clarifying_question_agent_tool,
    "faq_answering_agent_tool": faq_answering_agent_tool
}


tools = [litellm.utils.function_to_dict(available_functions[function_name]) for function_name in available_functions]
print(json.dumps(tools, indent=4))
# print(tools)

def supervisor_agent(message_history, user_input):
    message_history_copy = copy.deepcopy(message_history)
    message_history_to_pass = [{"role": "system", "content": supervisor_agent_system_prompt}]
    message_history_to_pass += message_history_copy
    response = litellm.completion(
        model = "openai/gpt-4.1",
        messages=message_history_to_pass,
        functions=tools
    )
    print(response)

    if response.is_function_call:
        print("is ")

    return response
