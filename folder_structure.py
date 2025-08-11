import os

FOLDERS = [
    "data",
    "embeddings",
    "vector_store",
    "configs",
    "pipelines",
    "tools",
    "app",
    "tests",
]

FILES = {
    "requirements.txt": "",
    "Dockerfile": "",
    "docker-compose.yml": "",
    "pyproject.toml": "",
    "README.md": "",
    ".dockerignore": "",

    # Config files
    "configs/.env": "# Add your environment variables here\n",
    "configs/config.yaml": "# Add your YAML configuration here\n",

    # Pipelines
    "pipelines/ingest.py": "",
    "pipelines/chunker.py": "",
    "pipelines/embedder.py": "",
    "pipelines/reranker.py": "",
    "pipelines/agent.py": "",

    # Tools
    "tools/document_loader.py": "",
    "tools/db_utils.py": "",

    # App
    "app/main.py": "",

    # Tests
    "tests/test_ingest.py": "",
    "tests/test_chunker.py": "",
    "tests/test_embedder.py": "",
    "tests/test_api.py": "",
}


def create_project_structure():
    print("📁 Creating folders...")
    for folder in FOLDERS:
        os.makedirs(folder, exist_ok=True)
        print(f"✅ {folder}")

    print("\n📄 Creating files...")
    for filepath, content in FILES.items():
        with open(filepath, "w") as f:
            f.write(content)
        print(f"✅ {filepath}")

    print("\n🚀 Project scaffold created successfully!")


if __name__ == "__main__":
    create_project_structure()
