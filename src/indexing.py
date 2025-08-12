import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path
import time

# --- 1. Define Paths ---
PROCESSED_DATA_PATH = Path(__file__).parent.parent / "data" / "processed" / "text_chunks.json"
INDEX_PATH = Path(__file__).parent.parent / "index"

# --- 2. Define Model ---
# We use a popular, efficient model from Hugging Face
EMBEDDING_MODEL = 'multi-qa-mpnet-base-dot-v1'

def create_index():
    """
    Creates a FAISS index from the processed text chunks.
    """
    print("🚀 Starting index creation...")
    
    # --- 3. Ensure output directory exists ---
    INDEX_PATH.mkdir(parents=True, exist_ok=True)

    # --- 4. Load the processed text chunks ---
    if not PROCESSED_DATA_PATH.exists():
        print(f"❌ Error: Processed data file not found at {PROCESSED_DATA_PATH}")
        print("   Please run the ingestion script first: `python src/ingestion.py`")
        return

    with open(PROCESSED_DATA_PATH, "r", encoding="utf-8") as f:
        documents = json.load(f)
    
    # Separate the texts from the metadata for easier handling
    texts = [doc["text"] for doc in documents]
    metadata = [doc["metadata"] for doc in documents]
    
    print(f"📚 Loaded {len(texts)} text chunks.")

  
    print(f"🌍 Loading embedding model: '{EMBEDDING_MODEL}'...")
    print("   (This may take a moment to download on the first run)")
    model = SentenceTransformer(EMBEDDING_MODEL)

  
    print("🧠 Generating embeddings for all text chunks...")
    embeddings = model.encode(texts, show_progress_bar=True, convert_to_numpy=True)
    print(f"   Generated {embeddings.shape[0]} embeddings of dimension {embeddings.shape[1]}.")

    
    print("🛠️ Building FAISS index...")
    d = embeddings.shape[1]  # Get the dimension of the embeddings
    index = faiss.IndexFlatL2(d) # Using a simple L2 distance index
    
    # FAISS requires float32. Our model might output float64.
    embeddings = embeddings.astype('float32') 
    
    index.add(embeddings)
    print(f"   Index built successfully. Total vectors in index: {index.ntotal}")

    
    faiss_index_path = INDEX_PATH / "faiss_index.bin"
    metadata_path = INDEX_PATH / "index_metadata.json"

    faiss.write_index(index, str(faiss_index_path))
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(documents, f, indent=2) 

    print("\n✅ Success! Indexing complete.")
    print(f"   FAISS index saved to: {faiss_index_path}")
    print(f"   Metadata saved to: {metadata_path}")


if __name__ == "__main__":
    start_time = time.time()
    create_index()
    end_time = time.time()
    print(f"⏱️ Total indexing time: {end_time - start_time:.2f} seconds.")