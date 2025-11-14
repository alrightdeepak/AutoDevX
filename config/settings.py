import os
from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config.constants import MODEL, BASE_URL
load_dotenv()
api_key=os.getenv("OPENAI_API_KEY")

def get_model_client():
    model_client = OpenAIChatCompletionClient(
    model=MODEL,
    api_key=api_key,
    base_url=BASE_URL)
    return model_client