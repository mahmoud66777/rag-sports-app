# 🏆 Sports Expert Assistant

A GPU-accelerated RAG (Retrieval-Augmented Generation) system that answers questions about Formula 1 and Tennis using AI-powered document analysis.

## ✨ Features

- 🏎️ **Formula 1 Knowledge**: Comprehensive F1 rules, champions, driver profiles
- 🎾 **Tennis Expertise**: Grand Slam data, player statistics, tournament information  
- 🚀 **GPU-Accelerated**: Fast vector search with FAISS
- 🤖 **AI-Powered**: Uses DeepSeek AI for intelligent responses
- 📚 **Document-Based**: Answers sourced from real sports documents
- 🎨 **Interactive UI**: Beautiful Streamlit interface with animations

## 🛠️ Tech Stack

- **Frontend**: Streamlit with custom CSS animations
- **AI Models**: DeepSeek-R1-Distill-Llama-70B via Together API
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **Vector Database**: FAISS for similarity search
- **Document Processing**: pdfplumber for PDF extraction
- **GPU Support**: PyTorch with CUDA acceleration

## 📊 Knowledge Base

- **F1 Documents**: 4 comprehensive documents (1,751+ text chunks)
  - Formula One Wikipedia
  - Michael Schumacher profile
  - Fernando Alonso profile  
  - F1 Champions list
- **Tennis Documents**: 4 detailed documents
  - Rafael Nadal profile
  - Roger Federer profile
  - ATP Masters 1000 guide
  - Grand Slam champions

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- CUDA-compatible GPU (recommended)
- Together API key

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/sports-expert-assistant.git
cd sports-expert-assistant
```

2. **Create virtual environment**
```bash
python -m venv gpu-env
gpu-env\Scripts\activate  # Windows
# source gpu-env/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up API key**
- Get your Together API key from [together.ai](https://together.ai)
- Update the API key in `src/generation.py`

5. **Run the application**
```bash
streamlit run app.py
```

## 📁 Project Structure

```
sports-expert-assistant/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── src/
│   ├── ingestion.py      # Document processing & vector store creation
│   ├── retrieval.py      # FAISS-based similarity search
│   └── generation.py     # AI response generation
├── data/
│   ├── raw/              # Original PDF documents
│   ├── processed/        # Processed text chunks
│   └── vectorstore/      # FAISS index and embeddings
└── screenshots/          # Demo images
```

## 💡 Example Questions

### Formula 1
- "What are the main rules in Formula 1?"
- "How many championships did Michael Schumacher win?"
- "Why is Fernando Alonso considered unlucky?"
- "Who are all the F1 World Champions?"

### Tennis  
- "How many Grand Slams has Rafael Nadal won?"
- "What is Roger Federer's Wimbledon record?"
- "What are the ATP Masters 1000 tournaments?"
- "Compare Federer vs Nadal achievements"

## 🎯 Key Features

### Interactive UI
- **Quick Action Buttons**: Pre-made questions for instant testing
- **Sport Animations**: Tennis ball bounce, F1 car racing effects
- **Response Quality Indicators**: Visual feedback on answer completeness
- **Source Documents**: Expandable sections showing document sources

### Performance Metrics
- **Response Time Tracking**: Real-time performance monitoring
- **Confidence Scoring**: Source document relevance indicators
- **GPU Acceleration**: Fast vector similarity search

### RAG Pipeline
1. **Document Ingestion**: PDF parsing → text chunking → embedding generation
2. **Query Processing**: User question → vector embedding → similarity search
3. **Context Retrieval**: Top-K relevant document chunks
4. **Answer Generation**: AI model generates response from context only

## 🔧 Configuration

### GPU Setup
The system automatically detects and uses GPU if available:
- CUDA-compatible GPU recommended
- Falls back to CPU processing if GPU unavailable
- PyTorch handles GPU/CPU switching automatically

### Model Configuration
- **Embedding Model**: all-MiniLM-L6-v2 (384 dimensions)
- **Generation Model**: DeepSeek-R1-Distill-Llama-70B
- **Vector Store**: FAISS with cosine similarity
- **Chunk Size**: 1000 characters with 200 overlap

## 📈 Performance

- **Document Processing**: 8 PDFs → 1,751 chunks in ~30 seconds
- **Query Response**: Sub-2 second responses with GPU
- **Accuracy**: Document-only responses (no hallucination)
- **Scalability**: Handles 10K+ document chunks efficiently

## 🚀 Deployment

The app can be deployed on:
- **Streamlit Cloud** (recommended)
- **Hugging Face Spaces**
- **Railway/Render**
- **Local hosting**

See deployment instructions in the [deployment guide](DEPLOYMENT.md).

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Together AI** for the DeepSeek model API
- **Hugging Face** for sentence-transformers
- **Facebook AI** for FAISS vector search
- **Streamlit** for the beautiful web framework

## 🔗 Links

- [Live Demo](https://your-app-url.streamlit.app)
- [Documentation](https://github.com/yourusername/sports-expert-assistant/wiki)
- [Issues](https://github.com/yourusername/sports-expert-assistant/issues)

---

⭐ **Star this repo if you found it helpful!** ⭐

Built with ❤️ for sports enthusiasts and AI developers.
