from analyzer import analyze
from vector_store import create_store, search_similar

# Step 1: Load news
with open("data/news.txt", "r") as f:
    news = f.read()

# Step 2: Initialize memory (simulate past data)
past_news = [
    "Inflation concerns caused banking stocks to rise last week",
    "Global slowdown impacted IT stocks negatively"
]

create_store(past_news)

# Step 3: Retrieve similar past news
similar_docs = search_similar(news)
context = "\n".join([doc.page_content for doc in similar_docs])

# Step 4: Analyze
result = analyze(news, context)

print("\n📊 AI Market Analysis:\n")
print(result)