import asyncio
from team.sdteam import software_development_team
from config.docker_utils import start_docker_container, stop_docker_container
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.base import TaskResult

async def main():
    sd_team, docker = software_development_team()
    try:
        await start_docker_container(docker)
        print("Docker container started for code execution.")
        task=input("Enter the software development task with requirements: ")
        async for message in sd_team.run_stream(task=task):
            if(isinstance(message, TextMessage)):
                print('==='*20)
                print(f"{message.source}: {message.content}")
            elif(isinstance(message, TaskResult)):
                print('Stop Reason:', message.stop_reason)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        await stop_docker_container(docker)

if __name__ == "__main__":
    asyncio.run(main())