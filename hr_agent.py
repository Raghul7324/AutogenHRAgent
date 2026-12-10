from dotenv import load_dotenv
load_dotenv()
import os
import asyncio
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console

MODEL_NAME = os.getenv("MODEL_NAME")

model_client = OpenAIChatCompletionClient(model =MODEL_NAME)
agent = AssistantAgent(name= "hr_assistant", model_client=model_client,
                       system_message="You are a HR Assistant who is expert in writing clear 5 line job description for hiring an employee"
                    )

async def main():
    await Console(agent.run_stream(task= "Write a 5 line sentence Job description in a bullet point for a Python Junior Developer"))
    await model_client.close()

asyncio.run(main())