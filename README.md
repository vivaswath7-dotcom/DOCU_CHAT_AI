# 📚 DocuChat AI – Intelligent Document Question Answering System

**DocuChat AI** is an AI-powered document question-answering application that allows users to upload PDF documents and interact with their content through natural language conversations.

Built using **Python, LangChain, Google Gemini, Hugging Face Embeddings and ChromaDB**, the application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate context-aware responses.

It also integrates **Tavily Search** to retrieve external web information when questions require information beyond the uploaded document.

---

## 🚀 Key Features

- **PDF Document Upload:** Upload PDF documents directly through an interactive Streamlit interface.
- **Document Processing:** Extracts PDF content and splits it into smaller chunks using Recursive Character Text Splitter.
- **Semantic Search:** Converts document chunks into vector embeddings using Hugging Face Sentence Transformers.
- **Vector Storage:** Stores and retrieves document embeddings using ChromaDB.
- **AI-Powered Question Answering:** Uses Google Gemini to generate natural language responses based on retrieved information.
- **RAG Agent:** Uses LangChain agents to coordinate document retrieval and web search tools.
- **Web Search Integration:** Uses Tavily Search to retrieve external and current information.
- **Conversational Memory:** Uses LangGraph's InMemorySaver checkpointer to maintain conversation context within a conversation thread.
- **Source References:** Displays retrieved document excerpts and page references alongside responses.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Agent Framework | LangChain Agents |
| RAG | Retrieval-Augmented Generation |
| Embedding Model | Hugging Face Sentence Transformers |
| Vector Database | ChromaDB |
| Document Loader | PyPDFLoader |
| Text Splitting | RecursiveCharacterTextSplitter |
| Web Search | Tavily Search |
| Conversation Memory | LangGraph InMemorySaver |
| Environment Management | Python dotenv |

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation architecture.

```text
             USER
               |
               v
       STREAMLIT FRONTEND
             app.py
               |
               v
        PDF DOCUMENT UPLOAD
               |
               v
          PyPDFLoader
               |
               v
    RecursiveCharacterTextSplitter
               |
               v
       Hugging Face Embeddings
               |
               v
          CHROMA DB
               |
               |
       USER ASKS A QUESTION
               |
               v
        LANGCHAIN RAG AGENT
               |
          +----+----+
          |         |
          v         v
     PDF RETRIEVAL  TAVILY SEARCH
          |         |
          +----+----+
               |
               v
          GOOGLE GEMINI
               |
               v
       GENERATED RESPONSE
               |
               v
       ANSWER + SOURCES
               |
               v
       STREAMLIT FRONTEND
```

## 📂 Project Structure

```text
DocuChat-AI/
│
├── app.py                 # Streamlit frontend
│
├── main.py                # RAG pipeline and agent logic
│
├── requirements.txt       # Python dependencies
│
├── .env                   # API keys (not committed)
│
├── .gitignore             # Ignored files
│
└── chroma_langchain_db/   # Local vector database
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuChat-AI.git
cd DocuChat-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the root directory.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain your API keys:

- Google Gemini: https://aistudio.google.com/
- Tavily: https://tavily.com/

**Important:** Never commit your `.env` file or expose API credentials on GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

## 💡 How to Use

1. Launch the DocuChat AI application.
2. Upload a PDF document through the Streamlit interface.
3. Wait for the document to be processed and stored in ChromaDB.
4. Enter a question related to the uploaded document.
5. The RAG agent retrieves relevant information from the vector database.
6. Google Gemini generates a natural language response.
7. View the retrieved source excerpts and page references.
8. Ask follow-up questions using conversational memory.
9. Use web search for questions requiring external information.

## 🎯 Learning Outcomes

Through this project, I explored and implemented:

- Building an end-to-end RAG pipeline.
- Working with document loaders and text splitters.
- Generating and storing vector embeddings.
- Performing semantic similarity search.
- Integrating LLMs using LangChain.
- Building tool-enabled AI agents.
- Connecting external search APIs.
- Implementing conversational memory.
- Developing an interactive AI application using Streamlit.

## 🔮 Future Improvements

- Support for multiple document formats such as DOCX and TXT.
- Multi-document upload and management.
- Improved source citations and retrieval accuracy.
- Persistent conversation history.
- User authentication and independent workspaces.
- Cloud deployment and scalable vector storage.

## 👨‍💻 Author

**Vivaswath**

Computer Science Student | Aspiring AI Engineer

Interested in Generative AI, LLM Applications, RAG Systems and Agentic AI.

---

⭐ If you find this project interesting, consider giving the repository a star!
