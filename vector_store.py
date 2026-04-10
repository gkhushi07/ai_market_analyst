from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = None

def create_store(news_list):
    global db
    db = FAISS.from_texts(news_list, embeddings)

def search_similar(query):
    if db is None:
        return []
    return db.similarity_search(query, k=3)