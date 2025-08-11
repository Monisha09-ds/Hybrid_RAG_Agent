import sys
from pathlib import Path
import logging

# Add project root to system path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from tools.document_loader import DocumentLoader
from tools.db_utils import ChromaDBHandler
from pipelines.chunker import Chunker
from pipelines.embedder import Embedder
from tools.config_loader import config

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def run_ingestion():
    logging.info("🔍 Starting document ingestion...")

    loader = DocumentLoader(config.DATA_PATH)
    all_docs = loader.load_all_documents()

    if not all_docs:
        logging.warning("No documents found for ingestion.")
        return

    chunker = Chunker(chunk_size=config.CHUNK_CONFIG.get("size", 500), overlap=config.CHUNK_CONFIG.get("overlap", 100))
    embedder = Embedder()
    db_handler = ChromaDBHandler(config.COLLECTION_NAME)

    for filename, blocks in all_docs.items():
        logging.info(f"📄 Processing file: {filename}")
       
        
        # Debugging step: log the raw blocks of text
        logging.debug(f"Raw text blocks from {filename}: {blocks}")
        # Chunk the document
        chunks = chunker.chunk_document(filename, blocks)
        if not chunks:
            logging.debug(f"Generated chunks for {filename}: {chunks[:3]}...")
        else:
            logging.warning(f"No valid chunks found for file: {filename}")
            continue
        
        # Embed chunks
        embeddings = embedder.embed_chunks(chunks)

        # Ensure embeddings and chunk data are non-empty
        if len(chunks) == 0 or len(embeddings) == 0:
            logging.warning(f"Skipping empty chunks or embeddings for file: {filename}")
            continue

        # Prepare document IDs and metadata
        doc_ids = [chunk["chunk_id"] for chunk in chunks]
        metadata = [{"source": chunk["source"], "position": chunk["position"]} for chunk in chunks]

        # Add embeddings to the vector store
        db_handler.add_embeddings([chunk["text"] for chunk in chunks], embeddings, doc_ids, metadata)
        logging.info(f"✅ Finished embedding and storing {len(chunks)} chunks from '{filename}'")

    logging.info("🚀 Ingestion complete.")

if __name__ == "__main__":
    run_ingestion()
