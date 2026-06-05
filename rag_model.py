import faiss
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

data = pd.read_csv("data/indian_culture.csv")

documents = data["description"].astype(str).tolist()

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(documents)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.array(embeddings))

def search(query, k=3):
    q = model.encode([query])
    _, idx = index.search(np.array(q), k)

    return "\n\n".join([documents[i] for i in idx[0]])