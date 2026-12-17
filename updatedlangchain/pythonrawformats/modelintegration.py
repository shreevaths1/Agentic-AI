import os
from dotenv import load_dotenv
load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

from langchain_groq import ChatGroq

input_ = input("Hi! How can help you?")
# print("\n")
try:
    model = ChatGroq(model="openai/gpt-oss-120b")
    for chunk in model.stream(input_):
        print(chunk.text, end="", flush=True)
except Exception as e:
    print(e)