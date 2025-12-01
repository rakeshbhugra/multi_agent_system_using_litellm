from pydantic import BaseModel

class State(BaseModel):
    user_input: str
    messages: list[dict]
    plan: str
    next_node: str
