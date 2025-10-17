
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma

def create_embeddings(df):
    texts = df.astype(str).apply(lambda row: ' | '.join(row.values), axis=1).tolist()
    embeddings = OpenAIEmbeddings()
    vectordb = Chroma.from_texts(texts, embedding=embeddings)
    return vectordb
