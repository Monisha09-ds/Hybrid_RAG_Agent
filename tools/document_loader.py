import os
from pathlib import Path
from typing import Dict, List

import fitz  # For PDFs
from docx import Document as DocxDocument  # For DOCX
from pptx import Presentation  # For PPTX

class DocumentLoader:
    def __init__(self, data_path: str = "./data"):
        self.data_path = Path(data_path)

    def load_all_documents(self) -> Dict[str, List[str]]:
        """
        Load supported documents (.pdf, .docx, .pptx) from a directory.

        Returns:
            Dict[str, List[str]]: {filename: list_of_text_blocks}
        """
        supported_exts = [".pdf", ".docx", ".pptx"]
        output = {}

        for file in self.data_path.glob("*"):
            if file.suffix.lower() in supported_exts:
                if file.suffix == ".pdf":
                    output[file.name] = self._load_pdf(file)
                elif file.suffix == ".docx":
                    output[file.name] = self._load_docx(file)
                elif file.suffix == ".pptx":
                    output[file.name] = self._load_pptx(file)

        return output

    def _load_pdf(self, filepath: Path) -> List[str]:
        doc = fitz.open(filepath)
        return [page.get_text().strip() for page in doc if page.get_text().strip()]

    def _load_docx(self, filepath: Path) -> List[str]:
        doc = DocxDocument(filepath)
        return [p.text.strip() for p in doc.paragraphs if p.text.strip()]

    def _load_pptx(self, filepath: Path) -> List[str]:
        prs = Presentation(filepath)
        slides = []
        for slide in prs.slides:
            text_items = [shape.text.strip() for shape in slide.shapes if hasattr(shape, "text") and shape.text.strip()]
            if text_items:
                slides.append(" | ".join(text_items))
        return slides
