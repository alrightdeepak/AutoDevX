from autogen_agentchat.agents import AssistantAgent
from config.settings import get_model_client
from agents.sysmsg import QASYSMSG

model_client = get_model_client()
def get_qa_tester_agent():
    qaTester=AssistantAgent(
        name="QATester",
        description="An expert QA Tester who designs and executes test plans to ensure software quality and functionality.",
        model_client=model_client,
        system_message=QASYSMSG)
    return qaTester