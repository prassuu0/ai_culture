from sentence_transformers import SentenceTransformer
import numpy as np

embed_model = SentenceTransformer("all-MiniLM-L6-v2")

topics = ["Festival", "Architecture", "Art", "Ritual", "Music"]

def detect_topic(text):
    emb = embed_model.encode([text])
    return topics[0]