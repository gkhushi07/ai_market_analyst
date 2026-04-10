def get_analysis_prompt(news, context=""):
    return f"""
You are a smart financial analyst.

Today's news:
{news}

Past related news:
{context}

Answer in this format:

1. Market Trend
2. Key Events
3. Sectors Impacted
4. Why it happened (simple)
5. Trend: New or continuation?
6. What to watch next
7. Teach me (concept explained simply)
8. Risk factors

Rules:
- Only use given data
- If unsure, say "I don't know"
"""