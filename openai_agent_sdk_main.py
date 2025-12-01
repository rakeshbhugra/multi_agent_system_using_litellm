from agents import Agent, Runner, SQLiteSession, function_tool

# SQLite - file-based or in-memory database
session = SQLiteSession("user_123", "conversations.db")


from dotenv import load_dotenv

load_dotenv()

@function_tool
def ask_clarifying_question_agent_tool(user_input: str) -> str:
    result = Runner.run_sync(
            ask_clarifying_question_agent,
            user_input,
            session=session
        )
    
    return result.final_output

@function_tool
def faq_answering_agent_tool(user_input: str) -> str:
    result = Runner.run_sync(
        faq_answering_agent,
        user_input,
        session=session
    )
    
    return result.final_output


ask_clarifying_question_agent = Agent(
    name="ask_clarifying_question_agent",
    instructions="You are a helpful assistant"
)

faq_answering_agent = Agent(
    name = "faq_answering_agent",
    instructions="You are a helpful assistant"
)

supervisor_agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant",
)

while True:
    user_input = input("U: ")

    result = Runner.run_sync(
            supervisor_agent,
            user_input,
            session=session
        )

    print("A:", result)
