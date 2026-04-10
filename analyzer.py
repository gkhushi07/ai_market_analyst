from transformers import pipeline
from prompts import get_analysis_prompt

generator = pipeline("text-generation", model="gpt2")

def analyze(news, context=""):
    prompt = get_analysis_prompt(news, context)
    result = generator(prompt, max_length=300, num_return_sequences=1)
    return result[0]["generated_text"]