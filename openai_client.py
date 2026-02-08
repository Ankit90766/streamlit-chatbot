import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

CONVERSATION_ID = "conv_69878ea6512c8196aa51bd9ac5de6a70038d19b2168e28b6"

def send_message(user_text):
    response = client.responses.create(
        model="gpt-4.1-mini",
        conversation=CONVERSATION_ID,
        input=user_text
    )

    return response.output_text
