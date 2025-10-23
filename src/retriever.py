import requests
from src.embedder import create_embeddings

OLLAMA_URL = "http://127.0.0.1:11434/v1/completions"

def ask_local_model(query, context):
    """
    Send the query and context to your local Ollama model
    """
    payload = {
        "model": "llama2",
        "prompt": f"Context:\n{context}\n\nQuestion: {query}",
    }

    response = requests.post(OLLAMA_URL, json=payload)
    return response.json()['choices'][0]['text']

def get_answer(df, query, k=3):
    """
    Retrieve top-k relevant chunks and ask local model
    """
    vectordb = create_embeddings(df)
    docs = vectordb.similarity_search(query, k=k)

    # Combine all retrieved chunks as context
    context = "\n".join([doc.page_content for doc in docs])

    # Ask local model
    answer = ask_local_model(query, context)
    return answer
