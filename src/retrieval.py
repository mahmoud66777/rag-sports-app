import json
import pickle
import faiss
import numpy as np
from typing import List, Dict
from pathlib import Path
from sentence_transformers import SentenceTransformer

class Retriever:
    """
    Enhanced retriever that loads FAISS index and provides semantic search.
    """
    
    def __init__(self):
        print("🚀 Initializing Retriever...")
        
        # Define paths
        self.vectorstore_path = Path(__file__).parent.parent / "data" / "vectorstore"
        self.faiss_index_path = self.vectorstore_path / "faiss_index.index"
        self.embeddings_path = self.vectorstore_path / "embeddings.pkl"
        self.processed_path = Path(__file__).parent.parent / "data" / "processed" / "text_chunks.json"
        
        # Initialize embedding model (load once)
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        
        # Load FAISS index and data
        self._load_index()
        
        print("✅ Retriever initialized successfully.")
    
    def _load_index(self):
        """Load FAISS index and associated data."""
        try:
            if not self.faiss_index_path.exists():
                print("⚠️ No FAISS index found. Please run ingestion first.")
                self.index = None
                self.texts = []
                self.metadatas = []
                return
            
            # Load FAISS index
            self.index = faiss.read_index(str(self.faiss_index_path))
            
            # Load embeddings and metadata
            with open(self.embeddings_path, "rb") as f:
                data = pickle.load(f)
                self.texts = data["texts"]
                self.metadatas = data["metadatas"]
                self.embeddings = data["embeddings"]
            
            print(f"📊 Loaded {len(self.texts)} chunks from vector store.")
            
        except Exception as e:
            print(f"❌ Error loading index: {e}")
            self.index = None
            self.texts = []
            self.metadatas = []
    
    def embed_query(self, query: str) -> np.ndarray:
        """Convert query to embedding using the same model as ingestion."""
        embedding = self.model.encode([query], normalize_embeddings=True)
        return np.array(embedding, dtype=np.float32)
    
    def search(self, query: str, k: int = 5) -> List[Dict]:
        """
        Search for top-k relevant chunks and return with metadata.
        
        Args:
            query (str): Search query
            k (int): Number of results to return
            
        Returns:
            List[Dict]: List of chunks with text and metadata
        """
        print(f"🔎 Searching for: '{query}'")
        
        # Check if index is available
        if self.index is None or len(self.texts) == 0:
            print("❌ No index available. Returning empty results.")
            return []
        
        try:
            # Get query embedding
            query_embedding = self.embed_query(query)
            
            # Search FAISS index
            scores, indices = self.index.search(query_embedding, min(k, len(self.texts)))
            
            # Build results
            results = []
            for i, (score, idx) in enumerate(zip(scores[0], indices[0])):
                if idx != -1 and idx < len(self.texts):  # Valid index
                    result = {
                        "text": self.texts[idx],
                        "metadata": self.metadatas[idx],
                        "score": float(score),
                        "rank": i + 1
                    }
                    results.append(result)
            
            print(f"✅ Found {len(results)} relevant chunks.")
            return results
            
        except Exception as e:
            print(f"❌ Error during search: {e}")
            return []
    
    def get_stats(self) -> Dict:
        """Get statistics about the loaded data."""
        if self.index is None:
            return {"status": "No index loaded", "chunks": 0}
        
        return {
            "status": "Active",
            "total_chunks": len(self.texts),
            "embedding_dimensions": self.embeddings.shape[1] if hasattr(self, 'embeddings') else 0,
            "index_type": "FAISS Inner Product (Cosine Similarity)"
        }
    
    def reload_index(self):
        """Reload the FAISS index and data."""
        print("🔄 Reloading retriever index...")
        self._load_index()
        return self.get_stats()

# Utility function for quick testing
def test_search(query: str = "What is F1?", k: int = 3):
    """Quick test function for the retriever."""
    retriever = Retriever()
    results = retriever.search(query, k)
    
    print(f"\n🔍 Test Search Results for: '{query}'")
    print("=" * 50)
    
    if results:
        for result in results:
            print(f"📄 Source: {result['metadata']['source']}")
            print(f"📊 Score: {result['score']:.4f}")
            print(f"📝 Text: {result['text'][:200]}...")
            print("-" * 30)
    else:
        print("No results found.")
    
    return results

if __name__ == "__main__":
    # Test the retriever
    test_search()
