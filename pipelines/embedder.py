import os
import sys
from pathlib import Path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))




from typing import List, Dict
import numpy as np
from sentence_transformers import SentenceTransformer
from tools.config_loader import config


# Use Hugging Face token (if set)
os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN")



class Embedder:
    def __init__(self, model_name: str = None):
        self.model_name = model_name or config.EMBED_MODEL
        self.model = SentenceTransformer(self.model_name)

    def embed_chunks(self, chunks: List[Dict]) -> List[Dict]:
        """
        Generate normalized embeddings for a list of text chunks.

        Args:
            chunks (List[Dict]): Each dict must contain a "text" field.

        Returns:
            List[Dict]: Each chunk dict updated with a "vector" field.
        """
        # texts = [chunk["text"] for chunk in chunks]
        # vectors = self.model.encode(texts, show_progress_bar=True)

        # normalized_vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

        # for i, chunk in enumerate(chunks):
        #     chunk["vector"] = normalized_vectors[i].tolist()

        # return chunks

        ###-------###
        # Generate embeddings for the chunks
        embeddings = self.model.encode(chunks, convert_to_numpy=True)
        # Ensure embeddings are 2D (even if only one chunk)
        embeddings = np.atleast_2d(embeddings)  # Makes sure it's 2D (n_samples, embedding_dim)

        # Normalize embeddings to unit vectors
        normalized_embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
        
        return normalized_embeddings

# if __name__ == "__main__":
#     sample_chunks = [
#         {"chunk_id": "abc123", "text": "The quick brown fox jumps over the lazy dog."},
#         {"chunk_id": "xyz789", "text": "Artificial Intelligence is transforming the world."}
#     ]

#     embedder = Embedder()
#     embedded_chunks = embedder.embed_chunks(sample_chunks)

#     for chunk in embedded_chunks:
#         print(f"{chunk['chunk_id']} → vector[:3] = {chunk['vector'][:3]}")
