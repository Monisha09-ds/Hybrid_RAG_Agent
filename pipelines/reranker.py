import sys
from pathlib import Path

# Add project root to system path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from typing import List, Dict
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import os

from tools.config_loader import config

# Optional: Hugging Face token support
os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN")


class Reranker:
    def __init__(self, model_name: str = None, device: str = None):
        self.model_name = model_name or config.RERANK_MODEL
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")

        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name).to(self.device)

    # def rerank(self, query: str, candidates: List[Dict], top_k: int = 3) -> List[Dict]:
    #     """
    #     Rerank a list of retrieved chunks based on the query.

    #     Args:
    #         query (str): The original user query.
    #         candidates (List[Dict]): Chunks with 'text' field.
    #         top_k (int): Number of top results to return.

    #     Returns:
    #         List[Dict]: Sorted top_k candidates with 'score'.
    #     """
    #     pairs = [(query, c["text"]) for c in candidates]
    #     inputs = self.tokenizer.batch_encode_plus(
    #         pairs,
    #         padding=True,
    #         truncation=True,
    #         return_tensors="pt",
    #         max_length=512
    #     ).to(self.device)

    #     with torch.no_grad():
    #         scores = self.model(**inputs).logits.squeeze(-1)

    #     # Attach scores to each candidate
    #     for i, candidate in enumerate(candidates):
    #         candidate["score"] = scores[i].item()

    #     # Sort by descending score
    #     reranked = sorted(candidates, key=lambda x: x["score"], reverse=True)

    #     return reranked[:top_k]
    
    def rerank(self, query: str, candidates: List[str]) -> List[str]:
        """
        Rerank the candidates based on their relevance to the query.

        Args:
            query: The query text.
            candidates: List of candidate document texts.

        Returns:
            List of reranked candidates.
        """
        # If candidates are strings, just use them directly
        if isinstance(candidates[0], str):  
            pairs = [(query, c) for c in candidates]  # Directly use c as string
        else:
            # If candidates are dictionaries, extract text field
            pairs = [(query, c["text"]) for c in candidates]

        # Apply reranking logic here, for now just return pairs
        # You can implement your custom ranking logic here based on your model
        return pairs


print("-"*60)

# if __name__ == "__main__":
#     reranker = Reranker()
#     query = "What is the impact of AI in education?"


#     candidate_chunks = [
#         {"chunk_id": "c1", "text": "AI is transforming education by personalizing learning."},
#         {"chunk_id": "c2", "text": "Stock markets fluctuate due to global inflation trends."},
#         {"chunk_id": "c3", "text": "AI-based tutors can adapt to individual student needs."}
#     ]

#     top_chunks = reranker.rerank(query, candidate_chunks)

#     for chunk in top_chunks:
#         print(f"\n✅ Chunk ID: {chunk['chunk_id']}")
#         print(f"🧠 Score: {chunk['score']:.4f}")
#         print(f"📄 Text: {chunk['text'][:100]}...")
