import pdfplumber
import json
import numpy as np
import faiss
import pickle
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import time

# --- 1. Define Paths ---
# Use pathlib for modern path handling
RAW_DATA_PATH = Path(__file__).parent.parent / "data" / "raw"
PROCESSED_DATA_PATH = Path(__file__).parent.parent / "data" / "processed"
VECTORSTORE_PATH = Path(__file__).parent.parent / "data" / "vectorstore"

# FAISS index paths
FAISS_INDEX_PATH = VECTORSTORE_PATH / "faiss_index.index"
EMBEDDINGS_PATH = VECTORSTORE_PATH / "embeddings.pkl"
METADATA_PATH = PROCESSED_DATA_PATH / "text_chunks.json"

def process_documents():
    """
    Reads PDFs from the raw data folder, extracts text, chunks it,
    and saves the chunks to a JSON file.
    """
    print("🚀 Starting document ingestion...")

    # --- 2. Ensure the output directories exist ---
    PROCESSED_DATA_PATH.mkdir(parents=True, exist_ok=True)
    VECTORSTORE_PATH.mkdir(parents=True, exist_ok=True)

    all_chunks = []
    pdf_files = list(RAW_DATA_PATH.glob("*.pdf"))

    if not pdf_files:
        print("❌ No PDF files found in data/raw. Please add your documents.")
        return

    print(f"📚 Found {len(pdf_files)} PDF files to process.")

    # --- 3. Initialize the Text Splitter ---
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    # --- 4. Process each PDF file ---
    for pdf_path in pdf_files:
        print(f"   Processing: {pdf_path.name}")
        try:
            full_text = ""
            with pdfplumber.open(pdf_path) as pdf:
                # Extract text from each page
                for page_num, page in enumerate(pdf.pages):
                    page_text = page.extract_text()
                    if page_text:
                        full_text += page_text + "\n"

            if full_text.strip():
                # Split the text into chunks
                chunks = text_splitter.split_text(full_text)
                
                for i, chunk in enumerate(chunks):
                    chunk_data = {
                        'text': chunk,
                        'metadata': {
                            'source': pdf_path.name,
                            'page': i + 1,
                            'file_path': str(pdf_path)
                        }
                    }
                    all_chunks.append(chunk_data)
                    
                print(f"      → Created {len(chunks)} chunks")
            else:
                print(f"      → Warning: No text extracted from {pdf_path.name}")
                
        except Exception as e:
            print(f"      → Error processing {pdf_path.name}: {e}")

    # --- 5. Save chunks to JSON ---
    if all_chunks:
        with open(METADATA_PATH, 'w', encoding='utf-8') as f:
            json.dump(all_chunks, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Saved {len(all_chunks)} text chunks to {METADATA_PATH}")
        return all_chunks
    else:
        print("❌ No text chunks were created. Check your PDF files.")
        return []

def build_vectorstore(chunks=None):
    """
    Build FAISS vectorstore from processed chunks.
    """
    print("� Building vector store...")
    
    # Load chunks if not provided
    if chunks is None:
        if not METADATA_PATH.exists():
            print("❌ No processed chunks found. Run process_documents() first.")
            return
        
        with open(METADATA_PATH, 'r', encoding='utf-8') as f:
            chunks = json.load(f)
    
    if not chunks:
        print("❌ No chunks to process.")
        return
    
    # --- 6. Initialize embedding model ---
    print("📥 Loading embedding model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    
    # --- 7. Extract texts and metadata ---
    texts = [chunk['text'] for chunk in chunks]
    metadatas = [chunk['metadata'] for chunk in chunks]
    
    print(f"🔍 Creating embeddings for {len(texts)} chunks...")
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)
    embeddings_array = np.array(embeddings, dtype=np.float32)
    
    # --- 8. Create FAISS index ---
    print("💾 Building FAISS index...")
    index = faiss.IndexFlatIP(embeddings_array.shape[1])  # Inner product for cosine similarity
    index.add(embeddings_array)
    
    # --- 9. Save FAISS index and embeddings ---
    faiss.write_index(index, str(FAISS_INDEX_PATH))
    
    with open(EMBEDDINGS_PATH, "wb") as f:
        pickle.dump({
            "texts": texts,
            "metadatas": metadatas,
            "embeddings": embeddings_array
        }, f)
    
    print(f"✅ Vector store built successfully!")
    print(f"   📄 Chunks: {len(texts)}")
    print(f"   📊 Embedding dimensions: {embeddings_array.shape[1]}")
    print(f"   💾 Saved to: {VECTORSTORE_PATH}")

def full_ingestion_pipeline():
    """
    Complete ingestion pipeline: process documents and build vectorstore.
    """
    print("🏗️ Starting full ingestion pipeline...")
    
    # Step 1: Process documents
    chunks = process_documents()
    
    if chunks:
        # Step 2: Build vectorstore
        build_vectorstore(chunks)
        print("🎉 Full ingestion pipeline completed successfully!")
    else:
        print("❌ Ingestion pipeline failed - no documents processed.")

if __name__ == "__main__":
    full_ingestion_pipeline()
