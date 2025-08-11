import os
from pathlib import Path
from huggingface_hub import snapshot_download
from dotenv import load_dotenv

# Load from .env
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

RERANK_MODEL = os.getenv("RERANK_MODEL", "BAAI/bge-reranker-base")
# LLM_MODEL = os.getenv("LLM_MODEL", "google/gemma-1.1-2b-it")

MODELS_TO_DOWNLOAD = {
    "reranker": RERANK_MODEL,
    "llm": LLM_MODEL,
}

def download_model(model_id: str, target_dir: str, hf_token: str = None):
    print(f"\n🔄 Downloading model: {model_id}")
    snapshot_download(
        repo_id=model_id,
        local_dir=target_dir,
        local_dir_use_symlinks=False,
        token=hf_token,
        resume_download=True,
    )
    print(f"✅ Downloaded to: {target_dir}")

if __name__ == "__main__":
    Path("models").mkdir(exist_ok=True)

    for key, model_id in MODELS_TO_DOWNLOAD.items():
        local_path = Path("models") / model_id.replace("/", "-")
        download_model(model_id, str(local_path), hf_token=HF_TOKEN)
