import os
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
print(project_root)
sys.path.append(str(project_root))

from pipelines.embedder import Embedder
from pipelines.reranker import Reranker
from pipelines.chunker import Chunker
from tools.db_utils import ChromaDBHandler
from pipelines.response_generator import ResponseGenerator
from tools.config_loader import config

class HybridRAGAgent:
    def __init__(self):
        # Initialize modules
        self.chunker = Chunker(config.CHUNK_CONFIG)
        self.embedder = Embedder()
        self.reranker = Reranker()
        self.response_generator = ResponseGenerator()
        self.db_handler = ChromaDBHandler(config.COLLECTION_NAME)

    def process_query(self, query: str):
        # Step 1: Convert query to embedding
        query_embedding = self.embedder.embed_query(query)

        # Step 2: Retrieve relevant documents
        retrieval_results = self.db_handler.query(query_embedding)

        # Step 3: Rerank retrieved documents
        reranked_results = self.reranker.rerank(query, retrieval_results['documents'])

        # Step 4: Generate a final response using the LLM
        response = self.response_generator.generate_response(query, reranked_results)
        
        return response

# Example usage
if __name__ == "__main__":
    agent = HybridRAGAgent()
    query = "What is the meaning of Context Engineering?"
    response = agent.process_query(query)
    print(response)
