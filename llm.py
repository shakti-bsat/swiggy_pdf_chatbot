import os
from groq import Groq

def initialize_llm():
    api_key = os.getenv("GROQ_API_KEY")
    
    

    if not api_key:
        raise ValueError("GROQ_API_KEY not found. Set it in environment variables.")

    return Groq(api_key=api_key)