from autogen_agentchat.agents import AssistantAgent
from config.settings import get_model_client
from agents.sysmsg import PMSYSMSG
model_client = get_model_client()

def get_product_manager_agent():
    product_manager = AssistantAgent(
        name="ProductManager",
        description="An expert Product Manager who defines software requirements and ensures successful product delivery.",
        model_client=model_client,
        system_message=PMSYSMSG
    )
    return product_manager