import os
from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter

load_dotenv()

llm = ChatOpenRouter(
    model="openrouter/free",
    temperature=0,
    api_key=os.getenv("OPENROUTER_API_KEY")
)
try:
    response = llm.invoke("Explain artificial intelligence briefly.")
    print(response.content)

except Exception as e:
    print("ERROR:", repr(e))
    print("DETAILS:", getattr(e, "response_data", "No additional details"))