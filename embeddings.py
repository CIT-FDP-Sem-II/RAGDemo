from google import genai

from config import GOOGLE_API_KEY, EMBEDDING_MODEL

client = genai.Client(api_key = GOOGLE_API_KEY)

def generate_embedding(text: str):
    response = client.models.embed_content(model = EMBEDDING_MODEL, contents= text )
    print(response.embeddings)
    return response.embeddings[0].values


# em = generate_embedding(" Python is an interpreted dynamically typed language")
# print(len(em))
# print(em[:5])