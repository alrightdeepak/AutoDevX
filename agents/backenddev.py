from autogen_agentchat.agents import AssistantAgent
from config.settings import get_model_client
from agents.sysmsg import BEDSYSMSG

model_client = get_model_client()
def get_backend_developer_agent():
    backendDev=AssistantAgent(
        name="BackendDeveloper",
        description="An expert Backend Developer who designs, implements, and maintains server-side logic, databases, and APIs for web applications.",
        model_client=model_client,
        system_message=BEDSYSMSG)
    return backendDev