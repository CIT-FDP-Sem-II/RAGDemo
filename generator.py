from google import genai

from config import GOOGLE_API_KEY, GENERATION_MODEL

client = genai.Client(api_key = GOOGLE_API_KEY)

def generate_mcqs(context: str, topic: str, count: int = 5):
    prompt = f"""
    You are a technical assessment generator.
    Generate {count} mcqs about {topic}
    Use ONLY the information available in the context below.
    Do not use outside knowledge.

    CONTEXT
    =============
    {context}
    =============

    Requirements:
    1. Generate exactly {count} questions.
    2. Each question must have exactly 4 options.
    3. Options must be A,B,C and D
    4. Only one option must be correct
    5. Include the answer 
    6. Include a short explanation


    Return the result using this format:
    Question 1:
    <question>
    A. <option>
    B. <option>
    C. <option>
    D. <option>

    Answer: <A/B/C/D>

    Explnation:
    <explnation>
"""
    response = client.models.generate_content(model = GENERATION_MODEL, contents = prompt)
    return response.text