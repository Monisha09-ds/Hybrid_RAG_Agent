from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging

# Add project root to system path
import sys
from pathlib import Path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

# Import components
from pipelines.chunker import Chunker
from pipelines.embedder import Embedder
from tools.db_utils import ChromaDBHandler
from tools.config_loader import config
from pipelines.reranker import Reranker

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

app = FastAPI()

# Sample query request body
class QueryRequest(BaseModel):
    query: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the Hybrid RAG API!"}

@app.post("/query")
def handle_query(request: QueryRequest):
    query = request.query

    # Log the query
    logging.info(f"Received query: {query}")

    # Step 1: Retrieve top N results from ChromaDB
    retriever = ChromaDBHandler(config.COLLECTION_NAME)
    reranker = Reranker()

    # Step 2: Simulate retrieval of embeddings for the query
    # Retrieve relevant documents from the DB based on query
    query_embedding = Embedder().embed_chunks([query])[0]  # embedding for the query
    
    # Retrieve documents
    retrieval_results = retriever.query(query_embedding)
    if not retrieval_results:
        raise HTTPException(status_code=404, detail="No relevant results found")

    # Step 3: Rerank the retrieved results
    reranked_results = reranker.rerank(query, retrieval_results['documents'])

    # Simulate response generation (in production, this would be a large language model)
    response = {
        "query": query,
        "retrieved_documents": reranked_results,
        "status": "success"
    }

    return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
