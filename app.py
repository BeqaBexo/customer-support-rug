import streamlit as st
import os
import shutil
from src.document_processor import DocumentProcessor
from src.rag_engine import RAGEngine

# ===== კონფიგურაცია =====
st.set_page_config(
    page_title="AI Support Bot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ===== ფუნქციები =====
def init_rag():
    """Initialize RAG engine"""
    if 'rag' not in st.session_state:
        processor = DocumentProcessor()
        if os.path.exists("./chroma_db"):
            vs = processor.load_vector_store()
            st.session_state.rag = RAGEngine(vs)
        else:
            st.session_state.rag = None

def process_docs(files):
    """Process uploaded documents"""
    os.makedirs("data/uploads", exist_ok=True)
    for f in files:
        with open(f"data/uploads/{f.name}", "wb") as file:
            file.write(f.getbuffer())
    
    processor = DocumentProcessor()
    docs = processor.load_documents("data/uploads")
    vs = processor.create_vector_store(docs)
    st.session_state.rag = RAGEngine(vs)
    st.success(f"✅ {len(files)} ფაილი წარმატებით დამუშავდა!")

def clear_all():
    """Clear all data"""
    if os.path.exists("./chroma_db"):
        shutil.rmtree("./chroma_db")
    if os.path.exists("data/uploads"):
        shutil.rmtree("data/uploads")
    st.session_state.rag = None
    st.session_state.messages = []
    st.rerun()

# ===== ინიციალიზაცია =====
if 'messages' not in st.session_state:
    st.session_state.messages = []

init_rag()

# ===== CSS სტილები =====
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Georgian:wght@400;500;600&display=swap');

* {
    font-family: 'Noto Sans Georgian', sans-serif;
}

/* ===== PAGE BACKGROUND ===== */
.stApp {
    background: #f4f6f9;
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* ===== MAIN CONTAINER ===== */
.main .block-container {
    max-width: 850px;
    padding: 2rem 1rem;
}

/* ===== CHAT CARD ===== */
.messages-box {
    background: white;
    min-height: 480px;
    max-height: 600px;
    overflow-y: auto;
    padding: 1.5rem;
    border-radius: 16px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.06);
}

/* ===== HIDE AVATARS ===== */
[data-testid="chatAvatarIcon-user"],
[data-testid="chatAvatarIcon-assistant"] {
    display: none !important;
}

/* ===== MESSAGE WRAPPER ===== */
[data-testid="stChatMessage"] {
    background: transparent !important;
    padding: 0.4rem 0 !important;
}

/* ===== USER MESSAGE ===== */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    display: flex !important;
    justify-content: flex-end !important;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) 
[data-testid="stChatMessageContent"] {
    background: #2563eb !important;
    color: white !important;
    padding: 0.8rem 1.1rem !important;
    border-radius: 16px 16px 4px 16px !important;
    max-width: 70% !important;
    font-size: 0.93rem !important;
    line-height: 1.5 !important;
}

/* ===== AI MESSAGE ===== */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    display: flex !important;
    justify-content: flex-start !important;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) 
[data-testid="stChatMessageContent"] {
    background: #eef2f7 !important;
    color: #1e293b !important;
    padding: 0.8rem 1.1rem !important;
    border-radius: 16px 16px 16px 4px !important;
    max-width: 70% !important;
    font-size: 0.93rem !important;
    line-height: 1.5 !important;
}

/* ===== CHAT INPUT ===== */
.stChatInputContainer {
    background: white;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.08);
    margin-top: 1.2rem;
    padding: 0.3rem;
}

.stChatInputContainer textarea {
    border: none !important;
    padding: 0.7rem 0.9rem !important;
    font-size: 0.95rem !important;
}

.stChatInputContainer button {
    background: #2563eb !important;
    border-radius: 10px !important;
    width: 40px !important;
    height: 40px !important;
    box-shadow: none !important;
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1px solid #e5e7eb;
    padding: 2rem 1.2rem !important;
}

[data-testid="stSidebar"] h1 {
    color: #111827;
    font-size: 1.3rem;
    font-weight: 600;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #f9fafb !important;
    border: 1px solid #d1d5db !important;
    border-radius: 10px !important;
    padding: 1.2rem !important;
}

/* Hide default English text */
[data-testid="stFileUploader"] small {
    display: none !important;
}





/* ===== BUTTONS ===== */
.stButton > button {
    width: 100%;
    border-radius: 8px !important;
    padding: 0.6rem 0.9rem !important;
    font-weight: 500 !important;
    border: 1px solid #d1d5db !important;
    background: white !important;
    color: #111827 !important;
    transition: background 0.15s ease;
}


/* Primary */
button[kind="primary"] {
    background: #2563eb !important;
    color: white !important;
    border: none !important;
}

/* Secondary */
button[kind="secondary"] {
    background: #ef4444 !important;
    color: white !important;
    border: none !important;
}

/* ===== EMPTY STATE ===== */
.empty-state {
    text-align: center;
    padding: 3rem 1.5rem;
    color: #374151;
}

.empty-state-icon {
    font-size: 3.5rem;
    margin-bottom: 1rem;
}

.empty-state-text {
    font-size: 0.95rem;
    line-height: 1.6;
}

</style>
""", unsafe_allow_html=True)

# ===== SIDEBAR =====
with st.sidebar:
    st.title("📁 დოკუმენტები")
    st.markdown("---")
    
    files = st.file_uploader(
        "📎 ატვირთეთ ფაილები",
        type=['pdf', 'txt'],
        accept_multiple_files=True,
        help="PDF ან TXT ფაილები"
    )
    
    st.markdown("###")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("✅ დამუშავება", type="primary", use_container_width=True):
            if files:
                with st.spinner("⏳ მუშავდება..."):
                    process_docs(files)
                st.rerun()
            else:
                st.warning("⚠️ აირჩიეთ ფაილები")
    
    with col2:
        if st.button("🗑️ წაშლა", type="secondary", use_container_width=True):
            clear_all()
    
    st.markdown("---")
    
    if st.session_state.get('rag'):
        st.success("✅ სისტემა მზადაა")
        st.info(f"💬 {len(st.session_state.messages)} შეტყობინება")
    else:
        st.info("💡 ატვირთეთ დოკუმენტები")

# ===== HEADER =====

# ===== MESSAGES =====

if st.session_state.messages:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
else:
    st.markdown('''
    <div class="empty-state">
        <div class="empty-state-icon">💬</div>
        <div class="empty-state-text">
            გამარჯობა! 👋<br><br>
            მე ვარ თქვენი AI ასისტენტი.<br>
            ატვირთეთ დოკუმენტები და დამისვით კითხვები.
        </div>
    </div>
    ''', unsafe_allow_html=True)
    
# ===== CHAT INPUT =====
if st.session_state.get('rag'):
    if prompt := st.chat_input("💬 დაწერეთ შეტყობინება..."):
        # User message
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # AI response
        with st.spinner("🤔 ვფიქრობ..."):
            result = st.session_state.rag.query(prompt)
            response = result["answer"]
        
        # Assistant message
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
else:
    st.info("👈 პირველ რიგში ატვირთეთ დოკუმენტები სისტემის გასააქტიურებლად")   

st.markdown('</div>', unsafe_allow_html=True)

