from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()


embedding = OpenAIEmbeddings(model="text-embedding-3-large", dimensions= 32)
docs = [
    "Delhi is the capitalof India",
    "Kolkata Is the capital of West Bengal",
    "Jaipur is the capital of Rajasthan"
]
res = embedding.embed_documents(docs)
print(str(res)) 