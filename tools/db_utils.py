# import os
# import chromadb
# from chromadb.config import Settings
# from dotenv import load_dotenv
# from typing import List

# # Load environment variables
# load_dotenv()

# class ChromaDBHandler:
#     def __init__(self, collection_name: str):
#         self.collection_name = collection_name

#         # ✅ New Chroma Client initialization using persistent path
#         self.client = chromadb.PersistentClient(
#             path=os.getenv("VECTOR_DB_PATH", "./vector_store")
#         )

#         # ✅ Automatically create or fetch the collection
#         self.collection = self.client.get_or_create_collection(name=self.collection_name)

#     def add_embeddings(
#         self,
#         ids: List[str],
#         embeddings: List[List[float]],
#         metadatas: List[dict],
#         documents: List[str],
#     ):
#         self.collection.add(
#             ids=ids,
#             embeddings=embeddings,
#             metadatas=metadatas,
#             documents=documents,
#         )

#     def query(self, query_embedding: List[float], n_results: int = 5):
#         return self.collection.query(
#             query_embeddings=[query_embedding],
#             n_results=n_results,
#         )


###----###
import os
import chromadb
from chromadb.config import Settings
from dotenv import load_dotenv
from typing import List

# Load environment variables
load_dotenv()  # Load environment variables from .env file

class ChromaDBHandler:
    def __init__(self, collection_name: str):
        """
        Initialize the ChromaDBHandler with the specified collection name.
        """
        self.collection_name = collection_name

        # Initialize the Chroma client
        self.client = chromadb.PersistentClient(
            path=os.getenv("VECTOR_DB_PATH", "./vector_store")  # The path to store Chroma data
        )

        # Get or create collection
        self.collection = self.client.get_or_create_collection(name=self.collection_name)

    def add_embeddings(self, documents: List[str], embeddings: List[List[float]], ids: List[str], metadatas: List[dict]):
        """
        Add documents and their embeddings to the Chroma collection.
        """
        if not documents or not embeddings or not ids or not metadatas:
            raise ValueError("One or more required lists (documents, embeddings, ids, metadatas) are empty.")

        self.collection.add(
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids,
        )

    def query(self, query_embedding: List[float], top_k: int = 5):
        """
        Query the Chroma DB for the top `top_k` most relevant documents based on the query embedding.
        
        Args:
            query_embedding (List[float]): The query embedding (list or numpy array)
            top_k (int): The number of top results to retrieve.
        
        Returns:
            dict: A dictionary containing the top `k` results.
        """
        # Perform the query and get top_k results
        results = self.collection.query(
            query_embeddings=[query_embedding],  # The query embedding
            n_results=top_k  # Number of top results to fetch
        )

        # Return documents and metadata
        return results
