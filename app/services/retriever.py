import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
FAISS_PATH = os.path.join(BASE_DIR, "faiss_index")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    FAISS_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

def search_medicine(query: str, k: int = 5):
    docs = vectorstore.similarity_search(query, k=k)
    return [doc.metadata for doc in docs]
