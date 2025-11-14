from autogen_agentchat.agents import UserProxyAgent
def get_user_proxy_agent():
    user=UserProxyAgent(
        name="UserProxy",
        description="A user proxy agent that represents the end-user's perspective and requirements.",
        input_func=input
    )
    return user