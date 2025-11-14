from autogen_agentchat.agents import CodeExecutorAgent
from config.docker_exec import get_docker_code_executor
docker = get_docker_code_executor()
def get_code_executor_agent():
    code_executor_agent=CodeExecutorAgent(
            name="CodeExecutor",
            code_executor=docker)
    return code_executor_agent, docker