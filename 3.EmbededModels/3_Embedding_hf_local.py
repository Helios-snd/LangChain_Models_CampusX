from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model = "sentence-transformers/all-MiniLM-L6-v2")

text = "Kolkata Is the capital of West Bengal"

vector = embedding.embed_query(text)

print(str(vector))
