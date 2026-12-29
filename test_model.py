import os
import sys
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Windows console defaults to cp1252, which crashes on Unicode characters in LLM output
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)
try:
    response = llm.invoke("Explain artificial intelligence briefly.")
    print(response.content)

except Exception as e:
    print("ERROR:", repr(e))
    print("DETAILS:", getattr(e, "response_data", "No additional details"))