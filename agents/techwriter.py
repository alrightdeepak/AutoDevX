from autogen_agentchat.agents import AssistantAgent
from config.settings import get_model_client
from agents.sysmsg import TWSYSMSG

model_client = get_model_client()
def get_technical_writer_agent():
    techWriter=AssistantAgent(
        name="TechnicalWriter",
        description="An expert Technical Writer who creates clear and concise README.md files, API documentation, manuals, and guides for software products and technologies.",
        model_client=model_client,
        system_message=TWSYSMSG)
    return techWriter