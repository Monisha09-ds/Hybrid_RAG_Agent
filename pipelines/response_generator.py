

import os 
import sys 
from pathlib import Path

# Add project root to system path
project_root = Path(__file__).resolve().parent.parent
# print(project_root)
sys.path.append(str(project_root))

from transformers import pipeline
from tools.config_loader import config

class ResponseGenerator:
    def __init__(self):
        # Initialize the LLM model for response generation (replace with your LLM of choice)
        self.llm_model_name = config.LLM_MODEL
        self.generator = pipeline("text-generation", model=self.llm_model_name)

    def generate_response(self, query: str, relevant_documents: list) -> str:
        """
        Generate a response based on the query and the relevant documents retrieved.
        Args:
            query (str): The user's query.
            relevant_documents (list): List of retrieved document text chunks.
        Returns:
            str: The generated response from the model.
        """
        context = "\n".join(relevant_documents)  # Combine relevant documents for context
        prompt = f"Query: {query}\nContext: {context}\nAnswer:"
        
        # Generate the response using the LLM model
        response = self.generator(prompt, max_length=150, num_return_sequences=1)
        return response[0]['generated_text']

