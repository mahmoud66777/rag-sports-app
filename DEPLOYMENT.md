# Deployment Guide

## 🌐 Deployment Options

### 1. Streamlit Cloud (Recommended - Free)

**Steps:**
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set main file as `app.py`
5. Add secrets for API keys
6. Deploy!

**Environment Variables:**
```
TOGETHER_API_KEY = "your-api-key-here"
```

### 2. Hugging Face Spaces

**Steps:**
1. Create account at [huggingface.co](https://huggingface.co)
2. Create new Space with Streamlit
3. Upload all project files
4. Set environment variables
5. Deploy automatically

### 3. Railway

**Steps:**
1. Create `Procfile`:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Deploy via Railway dashboard
3. Set environment variables
4. Automatic deployment from GitHub

### 4. Local Network Deployment

**For local network access:**
```bash
streamlit run app.py --server.address=0.0.0.0 --server.port=8501
```

## ⚙️ Environment Variables

Required for deployment:
- `TOGETHER_API_KEY`: Your Together AI API key
- `STREAMLIT_DEPLOYMENT`: Set to "true" for production mode

## 📋 Pre-deployment Checklist

- [ ] All PDF documents in `data/raw/` folder
- [ ] API keys properly configured
- [ ] Requirements.txt updated
- [ ] README.md completed
- [ ] License file added
- [ ] .gitignore configured
- [ ] Test locally first

## 🔧 Performance Optimization

For production deployment:
- Use `faiss-gpu` for GPU instances
- Enable Streamlit caching
- Optimize model loading
- Monitor memory usage
