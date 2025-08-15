from .instructions import get_agent_instruction
from .tools import check_for_registered_student, register_new_student
from google.adk.agents import Agent

root_agent = Agent(
    name = "home_work_agent",
    model = "gemini-2.5-flash-lite",
    description = "Agent track home work of students and help them to finish on time",
    instruction = get_agent_instruction(),
    tools = [check_for_registered_student, register_new_student]

)