from agents.prodmgr import get_product_manager_agent
from agents.codeexec import get_code_executor_agent
from agents.frontenddev import get_frontend_developer_agent
from agents.backenddev import get_backend_developer_agent
from agents.qatester import get_qa_tester_agent
from agents.userproxy import get_user_proxy_agent
from agents.techwriter import get_technical_writer_agent
from autogen_agentchat.teams import MagenticOneGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from config.settings import get_model_client
from config.constants import TEXT_MENTION, MAX_TURNS

model_client = get_model_client()
def software_development_team():
    pm_agent=get_product_manager_agent()
    fe_agent=get_frontend_developer_agent()
    be_agent=get_backend_developer_agent()
    code_exec_agent, docker=get_code_executor_agent()
    qa_agent=get_qa_tester_agent()
    user_proxy_agent=get_user_proxy_agent()
    tech_writer_agent=get_technical_writer_agent()

    termination_condition = TextMentionTermination(TEXT_MENTION)
    team=MagenticOneGroupChat(
        participants=[pm_agent, fe_agent, be_agent, code_exec_agent, qa_agent, user_proxy_agent, tech_writer_agent],
        model_client=model_client,
        description='''A software development team consisting of a product manager, frontend developer, backend developer,
        code executor, QA tester, user proxy, and technical writer.
        The team collaborates to develop, test, and document software applications based on user requirements.
        The team will make separate files for every different component and functionality of the application.''',
        termination_condition=termination_condition,
        max_turns=MAX_TURNS
    )
    return team,docker