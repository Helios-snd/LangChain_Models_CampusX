
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding = HuggingFaceEmbeddings(model = "sentence-transformers/all-MiniLM-L6-v2")

docs = [
    "Delhi is the capitalof India",
    "Kolkata Is the capital of West Bengal",
    "Jaipur is the capital of Rajasthan"
]
vector = embedding.embed_documents(docs)

print(str(vector))