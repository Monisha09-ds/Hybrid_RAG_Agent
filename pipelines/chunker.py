from typing import List, Dict
import hashlib
from pathlib import Path
import os 
import sys 

# Add project root to system path
project_root = Path(__file__).resolve().parent.parent
# print(project_root)
sys.path.append(str(project_root))

from tools.config_loader import config

class Chunker:
    def __init__(self, chunk_size: int = None, overlap: int = None):
        self.chunk_size = chunk_size or config.CHUNK_CONFIG.get("size", 500)
        self.overlap = overlap or config.CHUNK_CONFIG.get("overlap", 100)

    def chunk_document(self, filename: str, text_blocks: List[str]) -> List[Dict]:
        """
        Chunk a single document (list of strings) into overlapping windows.

        Returns:
            List[Dict]: Each dict contains chunk_id, text, source, position
        """
        chunks = []
        for i, block in enumerate(text_blocks):
            start = 0
            block_len = len(block)
            while start < block_len:
                end = min(start + self.chunk_size, block_len)
                chunk_text = block[start:end].strip()

                if chunk_text:
                    chunk_id = self._generate_chunk_id(filename, i, start)
                    chunks.append({
                        "chunk_id": chunk_id,
                        "text": chunk_text,
                        "source": filename,
                        "position": f"block_{i}_chars_{start}_{end}"
                    })

                # Move start pointer with overlap
                start = end - self.overlap

        return chunks

    def _generate_chunk_id(self, filename: str, block_index: int, start_char: int) -> str:
        """Generate a hash ID based on file name and position."""
        hash_input = f"{filename}_{block_index}_{start_char}"
        return hashlib.md5(hash_input.encode()).hexdigest()
