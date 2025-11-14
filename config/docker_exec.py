from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from config.constants import WORK_DIR, TIMEOUT

def get_docker_code_executor():
    docker = DockerCommandLineCodeExecutor(
        image="python:3.9-slim",
        work_dir=WORK_DIR,
        timeout=TIMEOUT
    )
    return docker