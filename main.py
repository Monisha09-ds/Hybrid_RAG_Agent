# def main():
#     print("Hello from hybrid-rag!")

# from tools.config_loader import config
# print(config.EMBED_MODEL)
# print(config.CHUNK_CONFIG['size'])

# if __name__ == "__main__":
#     main()


modules = [
    "torch",
    "transformers",
    "chromadb",
    "PyMuPDF",
    "docx",
    "pptx",
    "dotenv",
    "yaml",
    "langchain",
    "fastapi",
    "uvicorn"
]

for mod in modules:
    try:
        __import__(mod)
        print(f"✅ {mod} loaded successfully.")
    except ImportError as e:
        print(f"❌ Failed to import {mod}: {e}")
