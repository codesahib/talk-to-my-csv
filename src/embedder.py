from sentence_transformers import SentenceTransformer
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter


class HuggingFaceEmbeddingsWrapper:
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    # Used by Chroma for document embeddings
    def embed_documents(self, texts):
        return self.model.encode(texts, convert_to_numpy=True).tolist()

    # Used by Chroma for query embedding
    def embed_query(self, text):
        return self.model.encode([text], convert_to_numpy=True).tolist()[0]

def create_embeddings(df, chunk_size=500, chunk_overlap=50):
    # Convert entire CSV to string
    full_text = df.to_string(index=False)

    # Split text into manageable chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks = splitter.split_text(full_text)

    # Initialize embeddings
    embeddings = HuggingFaceEmbeddingsWrapper()

    # Create vector store
    vectordb = Chroma.from_texts(chunks, embedding=embeddings)
    return vectordb
