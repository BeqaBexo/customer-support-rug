# 🤖 Customer Support RAG Agent

AI-powered customer support assistant using RAG (Retrieval-Augmented Generation) technology.

## ✨ Features

- 📄 Upload PDF and TXT documents
- 🤖 AI-powered responses in Georgian
- 💬 Beautiful chat interface with iPhone mockup
- 🔍 Vector-based document search
- ⚡ Real-time responses using Claude API

## 🛠️ Technologies

- **Streamlit** - Web interface
- **LangChain** - RAG pipeline
- **ChromaDB** - Vector database
- **Claude API** - AI responses
- **HuggingFace** - Text embeddings

## 📦 Installation

### 1. Clone repository
```bash
git clone https://github.com/BeqaBexo/customer-support-rag.git
cd customer-support-rag
```

### 2. Create virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create `.env` file in root directory:
```
ANTHROPIC_API_KEY=your_api_key_here
```

Get your API key from: https://console.anthropic.com/

### 5. Run application
```bash
streamlit run app.py
```

Open browser at: http://localhost:8501

## 📖 Usage

1. **Upload documents** - Use sidebar to upload PDF/TXT files
2. **Process documents** - Click "დამუშავება" button
3. **Ask questions** - Type your question in chat
4. **Get answers** - AI will respond based on your documents

## 🎨 Features

- ✅ Georgian language support
- ✅ Beautiful iPhone-style chat interface
- ✅ Document processing with vector embeddings
- ✅ Context-aware AI responses
- ✅ Real-time chat interaction

## 📂 Project Structure
```
customer-support-rag/
├── src/
│   ├── document_processor.py   # Document processing
│   ├── rag_engine.py            # RAG logic
│   └── ui/
│       └── prompts.py           # Georgian prompts
├── app.py                       # Main application
├── requirements.txt             # Dependencies
├── .env                         # API keys (not in git)
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## 🚀 Deployment

This app can be deployed on:
- Streamlit Cloud
- Heroku
- AWS
- Google Cloud

## 📝 License

MIT License

## 👤 Author

**Beqa Bexo**
- GitHub: [@BeqaBexo](https://github.com/BeqaBexo)

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

Made with ❤️ in Georgia 🇬🇪