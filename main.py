from src.tools.tools import web_search, scrape_url

result = web_search.invoke({
    "query": "Latest news on AI research"
})

print(result)