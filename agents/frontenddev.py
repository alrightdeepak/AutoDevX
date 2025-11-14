from autogen_agentchat.agents import AssistantAgent
from config.settings import get_model_client
from agents.sysmsg import FDSYSMSG

model_client = get_model_client ()
def get_frontend_developer_agent():
    frontendDev=AssistantAgent(
        name="FrontendDeveloper",
        description="An expert Frontend Developer who designs and implements the user interface and user experience of web applications using modern web technologies.",
        model_client=model_client,
        system_message=FDSYSMSG)
    return frontendDev