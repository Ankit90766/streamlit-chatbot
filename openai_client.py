import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

CONVERSATION_ID = "conv_6986d6f6ac708190b7e00c5fe74b053104bff3578b191aca"

def send_message(user_text):
    response = client.responses.create(
        model="gpt-4.1-mini",
        conversation=CONVERSATION_ID,
        input=user_text
    )

    return response.output_text
