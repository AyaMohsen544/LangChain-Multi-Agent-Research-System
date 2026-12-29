import sys
from src.piplines.pipline import run_research_pipeline

# Windows console defaults to cp1252, which crashes on Unicode characters in LLM output
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

topic = "The impact of artificial intelligence on the job market in 2026"
run_research_pipeline(topic)