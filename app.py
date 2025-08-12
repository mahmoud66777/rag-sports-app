import streamlit as st
import time
from src.retrieval import Retriever
from src.generation import Generator

st.set_page_config(
    page_title="Sports Expert Assistant", 
    page_icon="🏆",
    layout="wide"
)

# Custom CSS for animations
st.markdown("""
<style>
/* Tennis ball animation */
@keyframes tennis-bounce {
    0%, 100% { transform: translateY(0) rotate(0deg); }
    50% { transform: translateY(-20px) rotate(180deg); }
}

/* F1 car racing animation */
@keyframes f1-race {
    0% { transform: translateX(-100px); }
    100% { transform: translateX(100vw); }
}


.tennis-animation {
    animation: tennis-bounce 1s ease-in-out 3;
    font-size: 2em;
    display: inline-block;
}

.f1-animation {
    animation: f1-race 3s linear;
    font-size: 2em;
    display: inline-block;
    white-space: nowrap;
}

.football-animation {
    animation: football-roll 3s ease-in-out;
    font-size: 2em;
    display: inline-block;
}

/* Pulse effect for sports icons */
@keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.2); }
    100% { transform: scale(1); }
}

.sport-pulse {
    animation: pulse 0.5s ease-in-out 3;
    display: inline-block;
}

/* Gradient text for titles */
.gradient-text {
    background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1, #96ceb4);
    background-size: 400% 400%;
    background-clip: text;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: gradient 3s ease infinite;
}

@keyframes gradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Enhanced chat message styling */
.user-message {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 15px;
    border-radius: 15px;
    margin: 10px 0;
    color: white;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

.assistant-message {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    padding: 15px;
    border-radius: 15px;
    margin: 10px 0;
    color: white;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

/* Floating stats panel */
.stats-panel {
    position: fixed;
    top: 100px;
    right: 20px;
    background: rgba(255,255,255,0.95);
    padding: 15px;
    border-radius: 10px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    backdrop-filter: blur(10px);
    z-index: 1000;
    font-size: 0.9em;
}

/* Quick action buttons */
.quick-actions {
    display: flex;
    gap: 10px;
    margin: 20px 0;
    flex-wrap: wrap;
}

.quick-btn {
    background: linear-gradient(45deg, #667eea, #764ba2);
    color: white;
    padding: 8px 16px;
    border-radius: 20px;
    border: none;
    cursor: pointer;
    transition: transform 0.2s;
    font-size: 0.9em;
}

.quick-btn:hover {
    transform: scale(1.05);
}

/* Response quality indicator */
.quality-indicator {
    display: inline-block;
    margin-left: 10px;
    padding: 2px 8px;
    border-radius: 12px;
    font-size: 0.8em;
    font-weight: bold;
}

.quality-high { background: #4caf50; color: white; }
.quality-medium { background: #ff9800; color: white; }
.quality-low { background: #f44336; color: white; }
}
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="gradient-text">🏆 Sports Expert Assistant</h1>', unsafe_allow_html=True)

# Quick action buttons
st.markdown("""
<div class="quick-actions">
    <h4 style="width: 100%; margin-bottom: 10px;">🚀 Quick Questions:</h4>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🏎️ Who is the GOAT of F1?", key="f1_goat"):
        st.session_state.quick_question = "Who is considered the greatest Formula 1 driver of all time?"

with col2:
    if st.button("🎾 Federer vs Nadal", key="fed_nadal"):
        st.session_state.quick_question = "Compare Roger Federer and Rafael Nadal's achievements"

with col3:
    if st.button("🏆 F1 Champions", key="f1_champs"):
        st.session_state.quick_question = "List the Formula 1 World Champions"

# Welcome animation on first load
if "welcome_shown" not in st.session_state:
    st.session_state.welcome_shown = True
    welcome_placeholder = st.empty()
    welcome_placeholder.markdown("""
    <div style="text-align: center; font-size: 1.5em; margin: 20px 0;">
        <div class="sport-pulse">🏎️</div> 
        <div class="sport-pulse">🎾</div> 
        <div class="sport-pulse">⚽</div>
        <br>
        <span style="color: #4ecdc4;">Welcome to Sports Central!</span>
    </div>
    """, unsafe_allow_html=True)
    time.sleep(2)
    welcome_placeholder.empty()

# Initialize session state for models
if "models_loaded" not in st.session_state:
    st.session_state.models_loaded = False
    st.session_state.retriever = None
    st.session_state.generator = None

# Sidebar section
with st.sidebar:
    st.markdown("### 📋 About")
    st.info("""
    This Sports Expert Assistant uses advanced AI to answer questions about:
    
    🏎️ **Formula 1**
    🎾 **Tennis** """)
    
    st.markdown("### 💡 Example Questions")
    st.markdown("""
    - What are the main rules in Formula 1?
    - How is tennis scoring calculated?
    - Who has won the most Grand Slams?
    """)

    if st.button("🔄 Reload Models"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# Load models if not already loaded
if not st.session_state.models_loaded:
    with st.spinner("🚀 Loading AI models..."):
        try:
            st.session_state.retriever = Retriever()
            st.session_state.generator = Generator()
            st.session_state.models_loaded = True
            st.success("✅ Models loaded successfully!")
        except Exception as e:
            st.error(f"❌ Error loading models: {e}")
            st.stop()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages with enhanced styling
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # Add quality indicator for assistant responses
        if message["role"] == "assistant" and len(message["content"]) > 50:
            if len(message["content"]) > 300:
                quality = "high"
                quality_text = "High Quality"
            elif len(message["content"]) > 150:
                quality = "medium" 
                quality_text = "Good Quality"
            else:
                quality = "low"
                quality_text = "Basic"
            
            st.markdown(f'<span class="quality-indicator quality-{quality}">✨ {quality_text}</span>', 
                       unsafe_allow_html=True)

# Handle quick questions
if "quick_question" in st.session_state:
    prompt = st.session_state.quick_question
    del st.session_state.quick_question
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("assistant"):
        with st.spinner("🔍 Searching and generating response..."):
            try:
                context_chunks = st.session_state.retriever.search(query=prompt, k=4)
                answer = st.session_state.generator.generate_answer(query=prompt, context_chunks=context_chunks)
                
                if answer and len(answer.strip()) > 0:
                    st.markdown(answer)
                    
                    # Add sport-specific celebrations
                    query_lower = prompt.lower()
                    if "tennis" in query_lower or "federer" in query_lower or "nadal" in query_lower:
                        st.markdown('<div class="tennis-animation">🎾✨</div>', unsafe_allow_html=True)
                        time.sleep(1)
                    elif "f1" in query_lower or "formula" in query_lower or "champion" in query_lower:
                        st.markdown('<div class="f1-animation">🏎️🏆</div>', unsafe_allow_html=True)
                        time.sleep(1)
                        
                    with st.expander("📚 Source Documents"):
                        for i, chunk in enumerate(context_chunks, 1):
                            st.info(f"Source {i}: {chunk['metadata']['source']} (Page {chunk['metadata'].get('page', 'N/A')})")
                            st.markdown(f'<div style="color: black; background-color: #f0f0f0; padding: 10px; border-radius: 5px; margin: 5px 0;">{chunk["text"]}</div>', unsafe_allow_html=True)
                    
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    st.rerun()
                    
            except Exception as e:
                st.error(f"Error: {e}")

# Chat input
if prompt := st.chat_input("Ask about F1 or Tennis... (Press Enter to send)"):
    start_time = time.time()
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🔍 Searching and generating response..."):
            try:
                context_chunks = st.session_state.retriever.search(query=prompt, k=4)
                answer = st.session_state.generator.generate_answer(query=prompt, context_chunks=context_chunks)
                
                response_time = round(time.time() - start_time, 2)
                
                if answer and len(answer.strip()) > 0:
                    st.markdown(answer)
                    
                    # Response time and confidence indicator
                    st.markdown(f'<div style="font-size: 0.8em; color: #666; margin-top: 10px;">⚡ Response time: {response_time}s | 🎯 {len(context_chunks)} sources found</div>', 
                               unsafe_allow_html=True)
                    
                    # Add sport-specific celebrations with animations
                    query_lower = prompt.lower()
                    if "tennis" in query_lower or "federer" in query_lower or "nadal" in query_lower:
                        st.markdown('<div class="tennis-animation">🎾</div>', unsafe_allow_html=True)
                        time.sleep(1)
                    elif "f1" in query_lower or "formula" in query_lower:
                        st.markdown('<div class="f1-animation">🏎️💨</div>', unsafe_allow_html=True)
                        time.sleep(1)
                        
                    with st.expander("📚 Source Documents"):
                        for i, chunk in enumerate(context_chunks, 1):
                            confidence = chunk.get('score', 0)
                            confidence_emoji = "🟢" if confidence > 0.8 else "🟡" if confidence > 0.6 else "🔴"
                            st.info(f"{confidence_emoji} Source {i}: {chunk['metadata']['source']} (Page {chunk['metadata'].get('page', 'N/A')})")
                            st.markdown(f'<div style="color: black; background-color: #f0f0f0; padding: 10px; border-radius: 5px; margin: 5px 0;">{chunk["text"]}</div>', unsafe_allow_html=True)
                else:
                    st.error("No answer generated. Please try a different question.")

            except Exception as e:
                st.error(f"Error generating response: {e}")
                answer = "Sorry, I encountered an error."

    st.session_state.messages.append({"role": "assistant", "content": answer})

# Add footer with tips
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.9em; margin-top: 20px;">
    💡 <strong>Pro Tips:</strong> Ask specific questions for better results | Use keywords like "rules", "champions", "history" | 
    🚀 Powered by GPU-accelerated RAG with DeepSeek AI
</div>
""", unsafe_allow_html=True)