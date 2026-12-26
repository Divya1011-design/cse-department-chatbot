from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os

documents = []

# Read txt files
for file in os.listdir("data"):

    if file.endswith(".txt"):

        with open(f"data/{file}", "r", encoding="utf-8") as f:

            text = f.read()

            chunks = text.split("\n")

            for chunk in chunks:

                chunk = chunk.strip()

                if len(chunk) > 10:
                    documents.append(chunk)

# Load AI model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Create embeddings
doc_embeddings = model.encode(
    documents,
    convert_to_numpy=True
)

# Create FAISS index
dimension = doc_embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(doc_embeddings)

# Search function
def search(query):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    D, I = index.search(query_embedding, k=1)

    return documents[I[0][0]]