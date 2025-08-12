import re
from typing import List
from together import Together
import os

# Initialize Together client
client = Together(api_key="f76d0bca242a2e875f84b33fde7d5fdb9c50fe5f7ea4bd518992793ca1148e08")

def clean_text(text: str) -> str:
    """
    Cleans up repetitive boilerplate and excessive whitespace.
    """
    text = re.sub(r'(\bF1 regulations: Suspension and steering systems\b\s*)+', 
                  'F1 regulations: Suspension and steering systems ', text, flags=re.IGNORECASE)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def remove_thinking_process(text: str) -> str:
    """
    Remove any thinking process tags or patterns from the generated text.
    """
    # Remove thinking tags
    text = re.sub(r'<thinking>.*?</thinking>', '', text, flags=re.DOTALL)
    text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    
    # Remove markdown thinking sections
    text = re.sub(r'```thinking.*?```', '', text, flags=re.DOTALL)
    
    # Clean up extra whitespace
    text = re.sub(r'\n\s*\n', '\n\n', text)
    return text.strip()

class Generator:
    def __init__(self, model_name: str = "deepseek-ai/DeepSeek-R1-Distill-Llama-70B-free", max_tokens: int = 2048):
        print("🚀 Initializing Generator (Together API DeepSeek-R1-Distill-Llama-70B)...")
        self.model_name = model_name
        self.max_tokens = max_tokens
        print("✅ Generator initialized successfully.")

    def generate(self, query: str, retrieved_docs: List[str]) -> str:
        """
        Generates an answer using the retrieved documents as context via Together API.
        """
        print("🧠 Generating answer with Together API DeepSeek-R1-Distill-Llama-70B...")

        # Clean and deduplicate retrieved docs
        cleaned_docs = [clean_text(doc) for doc in retrieved_docs]
        cleaned_docs = list(dict.fromkeys(cleaned_docs))

        # Join docs into context (increased context length)
        context = "\n".join(cleaned_docs)
        if len(context) > 8000:  # Increased from 3000 to 8000
            context = context[:8000] + "..."

        # Build user prompt
        user_content = (
            f"Context:\n{context}\n\n"
            f"Question: {query}\n\n"
            f"Please provide a complete and detailed answer based ONLY on the information provided in the context above. "
            f"Do not include any thinking process or reasoning steps in your response. "
            f"Answer:"
        )

        messages = [
            {
                "role": "system", 
                "content": "You are a sports expert assistant. Answer questions based ONLY on the provided context. "
                          "If the information is not in the context, say 'I don't have that information in the provided documents.' "
                          "Provide complete, detailed answers without showing your thinking process. "
                          "Do not use any general knowledge outside of the provided context."
            },
            {"role": "user", "content": user_content}
        ]
        
        response = client.chat.completions.create(
            model=self.model_name,
            messages=messages,
            max_tokens=self.max_tokens,
            temperature=0.3,  # Reduced for more focused answers
            n=1,
            stop=None,
        )

        result = response.choices[0].message.content.strip()
        
        # Remove any thinking process that might slip through
        result = remove_thinking_process(result)
        
        print("✅ Answer generated successfully.")
        return result

    def generate_answer(self, query: str, context_chunks: List[dict]) -> str:
        """
        Generate an answer using retrieved context chunks.
        This method is called by the app.py file.

        Args:
            query (str): The user's question
            context_chunks (List[dict]): List of chunks with 'text' and 'metadata' keys

        Returns:
            str: Generated answer
        """
        # Extract text from context chunks
        retrieved_docs = [chunk['text'] for chunk in context_chunks]

        # Use the existing generate method
        return self.generate(query, retrieved_docs)
