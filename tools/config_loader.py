import os
from dotenv import load_dotenv
import yaml

import sys
from pathlib import Path

# Add project root to system path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))


class Config:
    def __init__(self, env_path: str = "configs/.env", yaml_path: str = "configs/config.yaml"):
        load_dotenv(env_path)

        with open(yaml_path, "r") as f:
            self.yaml_config = yaml.safe_load(f)

    @property
    def DATA_PATH(self):
        return os.getenv("DATA_PATH", "./data")

    @property
    def VECTOR_DB_PATH(self):
        return os.getenv("VECTOR_DB_PATH", "./vector_store")

    @property
    def EMBED_MODEL(self):
        return os.getenv("EMBED_MODEL")

    @property
    def RERANK_MODEL(self):
        return os.getenv("RERANK_MODEL")

    @property
    def LLM_MODEL(self):
        return os.getenv("LLM_MODEL")

    @property
    def CHUNK_CONFIG(self):
        return self.yaml_config.get("chunk", {})

    @property
    def RETRIEVAL_CONFIG(self):
        return self.yaml_config.get("retrieval", {})

    @property
    def PROMPT_TEMPLATE(self):
        return self.yaml_config.get("llm", {}).get("prompt_template", "")
    
    @property
    def COLLECTION_NAME(self):
        return os.getenv("COLLECTION_NAME", "hybrid_rag_collection")



# Singleton instance to import anywhere
config = Config()
