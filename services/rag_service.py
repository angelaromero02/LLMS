from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key= os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE")
)

def get_chat_response(file: str, message:str) -> str:

    try:
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            messages=[
                {
                  "role":"system",
                  "content": message
                },
                {
                  "role":"user",
                  "content": file,

                }
            ]         
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"Error: {e}")
        return "Error communicating with AI service."