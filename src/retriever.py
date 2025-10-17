
from langchain.chains import ConversationalRetrievalChain
from langchain.chat_models import ChatOpenAI
from src.embedder import create_embeddings

def get_answer(df, query):
    vectordb = create_embeddings(df)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    chain = ConversationalRetrievalChain.from_llm(llm, vectordb.as_retriever())
    result = chain.invoke({"question": query, "chat_history": []})
    return result["answer"]
