
import streamlit as st
import os
import tempfile
import hashlib

from main import ingest_pdf, docu_query


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DocuChat AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM DESIGN
# ==========================================

st.markdown("""

<style>

/* Main background */
.stApp {
    background-color: #f4f7fc;
    color: #1e293b;
}

/* Main content */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main headings */
h1, h2, h3, h4, h5 {
    color: #172554 !important;
    font-weight: 700 !important;
    font-family: "Segoe UI", Arial, sans-serif;
}

/* Paragraphs and normal text */
p, li, label, span {
    color: #334155;
    font-family: "Segoe UI", Arial, sans-serif;
}

/* Chat and document response tables */
[data-testid="stMarkdownContainer"] table {
    width: 100%;
    border-collapse: collapse;
    background: #ffffff;
    color: #334155;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 15px;
}

[data-testid="stMarkdownContainer"] th {
    background: #eaf2ff;
    color: #172554 !important;
    font-weight: 700;
    border: 1px solid #b8c4d6;
    padding: 10px 12px;
    text-align: left;
}

[data-testid="stMarkdownContainer"] td {
    color: #334155 !important;
    border: 1px solid #b8c4d6;
    padding: 10px 12px;
    line-height: 1.5;
}

[data-testid="stMarkdownContainer"] tr:nth-child(even) td {
    background: #f8fafc;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #ffffff;
    border-right: 1px solid #dce4ef;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #1d4ed8 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #334155 !important;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #243247 !important;
    font-weight: 600;
}

/* Captions */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #64748b !important;
}

/* Upload card */
.upload-card {
    background: #eaf4ff;
    border: 2px dashed #318ce7;
    border-radius: 18px;
    padding: 38px 20px;
    text-align: center;
    margin: 18px 0;
}

.upload-title {
    color: #173b68 !important;
    font-size: 24px;
    font-weight: 750;
}

.upload-text {
    color: #526780 !important;
    font-size: 15px;
}

/* Feature cards */
.feature-card {
    background: #ffffff;
    border: 1px solid #dfe7f1;
    border-radius: 14px;
    padding: 20px;
    min-height: 115px;
}

.feature-title {
    color: #172554 !important;
    font-size: 16px;
    font-weight: 700;
}

.feature-text {
    color: #64748b !important;
    font-size: 13px;
    line-height: 1.6;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1px solid #dce5f0;
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stFileUploader"] section {
    background: #ffffff;
}

[data-testid="stFileUploader"] button {
    background: #2563eb;
    color: #ffffff !important;
    border: none;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #ffffff;
    border: 1px solid #dfe7f1;
    border-radius: 14px;
    padding: 16px;
}

/* Chat input */
[data-testid="stChatInput"] {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 14px;
}

[data-testid="stChatInput"] textarea {
    color: #172554 !important;
    background: #ffffff !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748b !important;
}

/* Buttons */
.stButton > button {
    background: #2563eb;
    color: #ffffff !important;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

.stButton > button:hover {
    background: #1d4ed8;
    color: #ffffff !important;
}

/* Supported formats */
.format {
    display: inline-block;
    background: #dbeafe;
    color: #1d4ed8 !important;
    padding: 7px 14px;
    margin: 4px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}

</style>

""", unsafe_allow_html=True)


# ==========================================
# 3. SESSION STATE
# ==========================================

defaults = {
    "messages": [],
    "processed_hash": None,
    "document_name": None,
    "document_ready": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# 4. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        "<h2 style='color:#246fce;'>📚 DocuChat AI</h2>",
        unsafe_allow_html=True
    )

    st.caption("Your intelligent document assistant")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "📄 Documents",
            "💬 Conversations",
            "⚙️ Settings"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Your Workspace")

    if st.session_state.document_ready:

        st.success("Document processed")

        st.caption(st.session_state.document_name)

    else:

        st.info("No document uploaded")

    st.divider()

    st.markdown("### System")

    st.markdown(
        "<span style='color:#16a34a;'>● AI Assistant Ready</span>",
        unsafe_allow_html=True
    )

    st.caption("LangChain • Chroma • Gemini")


# ==========================================
# 5. HOME PAGE
# ==========================================

if page == "🏠 Home":

    # Header
    col1, col2 = st.columns([5, 1])

    with col1:

        st.markdown(
            '<div class="main-heading">Upload Documents</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="sub-heading">'
            'Upload your documents and start asking questions.'
            '</div>',
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            '<div style="text-align:right;padding-top:12px;">'
            '<span class="status">● AI Ready</span>'
            '</div>',
            unsafe_allow_html=True
        )

    # Upload section
    st.markdown("""
        <div class="upload-card">
            <div class="upload-icon">☁️</div>
            <div class="upload-title">Drop files here</div>
            <div class="upload-text">
                Upload your PDF documents and ask questions
                with AI-powered document search.
            </div>
        </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose your PDF",
        type=["pdf"],
        accept_multiple_files=False,
        label_visibility="collapsed"
    )

    # Process uploaded PDF
    if uploaded_file is not None:

        file_bytes = uploaded_file.getvalue()

        file_hash = hashlib.sha256(
            file_bytes
        ).hexdigest()

        if file_hash != st.session_state.processed_hash:

            with st.spinner("Reading and processing your PDF..."):

                temp_path = None

                try:

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temp_file:

                        temp_file.write(file_bytes)
                        temp_path = temp_file.name

                    # Connect to backend ingestion function
                    chunk_count = ingest_pdf(temp_path)

                    st.session_state.processed_hash = file_hash
                    st.session_state.document_name = uploaded_file.name
                    st.session_state.document_ready = True
                    st.session_state.messages = []

                    st.success(
                        f"Successfully processed {uploaded_file.name}! "
                        f"Created {chunk_count} text chunks."
                    )

                except Exception as error:

                    st.session_state.document_ready = False

                    st.error(
                        f"Document processing failed: {error}"
                    )

                finally:

                    if temp_path and os.path.exists(temp_path):
                        os.remove(temp_path)

        else:

            st.success(
                f"Document ready: {uploaded_file.name}"
            )

    # Features
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        "<h4 style='text-align:center;color:#8994a5;'>"
        "WHAT HAPPENS TO YOUR DOCUMENTS"
        "</h4>",
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">🧠 AI Processing</div>
            <div class="feature-text">
                Automatic document extraction and
                intelligent text processing.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">⚡ Smart Search</div>
            <div class="feature-text">
                Semantic search using embeddings
                and vector database technology.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">🛡️ AI Answers</div>
            <div class="feature-text">
                Ask questions and get answers
                grounded in retrieved information.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Supported formats
    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div style="text-align:center;color:#8994a5;">
            Supported formats:
            <span class="format">PDF</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ======================================
    # CHAT SECTION
    # ======================================

   
# ======================================
# CHAT SECTION
# ======================================

st.divider()

st.markdown("## 💬 Chat with your document")

if st.session_state.document_ready:

    st.caption(
        f"Currently using: {st.session_state.document_name}"
    )

    # Display previous conversations
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                with st.expander("📄 View sources"):
                    for source in message["sources"]:
                        st.caption(source)

else:
    st.info("📄 Upload a PDF above to start chatting with DocuChat AI.")


# Chat input is always visible
user_query = st.chat_input(
    "Upload a PDF first, then ask anything...",
    disabled=not st.session_state.document_ready
)

if user_query:

    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):

        with st.spinner("Searching your document..."):

            try:
                result = docu_query(user_query)

                answer = result["answer"]
                source_documents = result["source_documents"]

                st.markdown(answer)

                sources = []

                for document in source_documents:

                    page = document.metadata.get("page", "Unknown")

                    if isinstance(page, int):
                        page += 1

                    snippet = document.page_content[:250].replace("\n", " ")

                    sources.append(f"Page {page}: {snippet}")

                if sources:
                    with st.expander("📄 View sources"):
                        for source in sources:
                            st.caption(source)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")

# ==========================================
# 6. DOCUMENTS PAGE
# ==========================================

elif page == "📄 Documents":

    st.title("📄 Your Documents")

    st.caption("Manage your current uploaded document.")

    if st.session_state.document_ready:

        st.success("Document available")

        st.markdown(
            f"**Document:** {st.session_state.document_name}"
        )

        if st.button("Remove document from this session"):

            st.session_state.document_ready = False
            st.session_state.document_name = None
            st.session_state.processed_hash = None
            st.session_state.messages = []

            st.rerun()

    else:

        st.info("No documents uploaded. Go to Home to upload a PDF.")


# ==========================================
# 7. CONVERSATIONS PAGE
# ==========================================

elif page == "💬 Conversations":

    st.title("💬 Conversations")

    if st.session_state.messages:

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

    else:

        st.info("Your conversations will appear here.")


# ==========================================
# 8. SETTINGS PAGE
# ==========================================

elif page == "⚙️ Settings":

    st.title("⚙️ Settings")

    st.markdown("### Application Information")

    st.write("Application: DocuChat AI")
    st.write("Frontend: Streamlit")
    st.write("Framework: LangChain")
    st.write("Vector Database: Chroma")
    st.write("Embeddings: Hugging Face")
    st.write("LLM: Google Gemini")
    st.write("Web Search: Tavily")

    st.info("Currently supporting PDF documents.")
