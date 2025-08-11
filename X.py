# # def main():
# #     print("Hello from hybrid-rag!")

# # from tools.config_loader import config
# # print(config.EMBED_MODEL)
# # print(config.CHUNK_CONFIG['size'])

# # if __name__ == "__main__":
# #     main()


# modules = [
#     "torch",
#     "transformers",
#     "chromadb",
#     "PyMuPDF",
#     "docx",
#     "pptx",
#     "dotenv",
#     "yaml",
#     "langchain",
#     "fastapi",
#     "uvicorn"
# ]

# for mod in modules:
#     try:
#         __import__(mod)
#         print(f"✅ {mod} loaded successfully.")
#     except ImportError as e:
#         print(f"❌ Failed to import {mod}: {e}")
# 



# from tools.document_loader import DocumentLoader

# loader = DocumentLoader(data_path="./data")
# results = loader.load_all_documents()

# for fname, chunks in results.items():
#     print(f"📄 {fname} - {len(chunks)} chunks")
#     for i, chunk in enumerate(chunks[:2]):
#         print(f"  Chunk {i+1}: {chunk[:80]}...\n")

import os

# Check if the cache path is set correctly
print("Cache path:", os.getenv("TRANSFORMERS_CACHE"))

from transformers import pipeline

generator = pipeline("reranker", 
                     model="BAAI-bge-reranker-base", 
                     cache_dir="E:\office_work\Hybrid_RAG\models\BAAI-bge-reranker-base")