import streamlit as st
import os

from ingest import ingest_pdf
from chat import ask_question

# =========================
# Page Configuration
# =========================
st.set_page_config(
    page_title="RAG Engine - By Roger",      # Updated tab title
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================
# Session State
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_pdf" not in st.session_state:
    st.session_state.current_pdf = None

if "pdf_processed" not in st.session_state:
    st.session_state.pdf_processed = False

# =========================
# Professional Dark Theme CSS
# =========================
st.markdown("""
<style>
    /* Global dark theme */
    .main {
        background-color: #0d1117;
        color: #e6edf3;
    }
    .stApp {
        background-color: #0d1117;
    }
    .stApp > header {
        background-color: #161b22 !important;
        border-bottom: 1px solid #30363d;
    }

    /* Sidebar */
    .css-1d391kg {
        background-color: #161b22 !important;
        border-right: 1px solid #30363d;
    }
    .css-1d391kg .stMarkdown, .css-1d391kg .stCaption, .css-1d391kg .stInfo {
        color: #e6edf3;
    }

    /* Header / Title */
    .app-title {
        font-size: 2.2rem;
        font-weight: 600;
        letter-spacing: -0.5px;
        color: #f0f6fc;
        margin-bottom: 0.1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .app-title .logo {
        font-size: 2rem;
        background: linear-gradient(135deg, #58a6ff, #d2a8ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 0 0.25rem;
    }
    .app-title .highlight {
        color: #58a6ff;
        font-weight: 400;
    }
    .app-subtitle {
        font-size: 0.95rem;
        color: #8b949e;
        margin-bottom: 1.5rem;
        border-bottom: 1px solid #30363d;
        padding-bottom: 0.75rem;
    }

    /* Chat messages */
    .stChatMessage {
        padding: 1rem 1.25rem;
        border-radius: 0.75rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.4);
        line-height: 1.6;
    }
    .stChatMessage.user {
        background-color: #1f2937;
        border-left: 4px solid #58a6ff;
    }
    .stChatMessage.assistant {
        background-color: #161b22;
        border-left: 4px solid #d2a8ff;
    }
    .stChatMessage .stMarkdown {
        color: #e6edf3;
    }

    /* File uploader */
    .uploaded-file-info {
        background-color: #1f2937;
        padding: 0.75rem 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #58a6ff;
        margin: 0.5rem 0;
        color: #e6edf3;
        font-size: 0.9rem;
    }

    /* Buttons */
    .stButton button {
        width: 100%;
        border-radius: 0.5rem;
        font-weight: 500;
        transition: all 0.2s;
        background-color: #2d3748;
        color: #e6edf3;
        border: 1px solid #4a5568;
        padding: 0.5rem 1rem;
    }
    .stButton button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.3);
        background-color: #3d4a5c;
        border-color: #6b7b8d;
    }
    /* Process button */
    div[data-testid="stButton"]:has(> button[key="process_pdf"]) button {
        background-color: #1f6feb;
        color: white;
        border: none;
        font-weight: 600;
    }
    div[data-testid="stButton"]:has(> button[key="process_pdf"]) button:hover {
        background-color: #388bfd;
        box-shadow: 0 2px 8px rgba(31,111,235,0.4);
    }
    /* Clear chat button */
    div[data-testid="stButton"]:has(> button[key="clear_chat"]) button {
        background-color: #da3633;
        color: white;
        border: none;
    }
    div[data-testid="stButton"]:has(> button[key="clear_chat"]) button:hover {
        background-color: #f85149;
    }

    /* Status badge */
    .status-badge {
        display: inline-block;
        background-color: #238636;
        color: white;
        padding: 0.2rem 0.8rem;
        border-radius: 9999px;
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 0.3px;
        text-transform: uppercase;
    }
    .status-container {
        background-color: #1f2937;
        padding: 0.75rem 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #238636;
    }

    /* Divider */
    hr {
        margin: 1.5rem 0;
        border: 0;
        border-top: 1px solid #30363d;
    }

    /* Footer – right bottom */
    .footer {
        position: fixed;
        bottom: 16px;
        right: 24px;
        color: #8b949e;
        font-size: 0.85rem;
        z-index: 999;
        background: rgba(22,27,34,0.8);
        padding: 0.4rem 1.2rem;
        border-radius: 30px;
        backdrop-filter: blur(6px);
        border: 1px solid #30363d;
        box-shadow: 0 2px 10px rgba(0,0,0,0.5);
        letter-spacing: 0.3px;
        transition: all 0.3s ease;
    }
    .footer:hover {
        background: rgba(22,27,34,0.95);
        border-color: #58a6ff;
        box-shadow: 0 0 20px rgba(88,166,255,0.15);
    }

    /* Spinner */
    .stSpinner > div {
        color: #58a6ff !important;
    }

    /* Chat input */
    .stChatInput textarea {
        background-color: #1f2937 !important;
        color: #e6edf3 !important;
        border: 1px solid #4a5568 !important;
        border-radius: 0.75rem !important;
        padding: 0.75rem !important;
        font-size: 0.95rem !important;
    }
    .stChatInput textarea:focus {
        border-color: #58a6ff !important;
        box-shadow: 0 0 0 2px rgba(88,166,255,0.25) !important;
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #161b22;
    }
    ::-webkit-scrollbar-thumb {
        background: #4a5568;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #6b7b8d;
    }

    /* Info/Warning boxes in sidebar */
    .stInfo, .stSuccess, .stWarning {
        background-color: #1f2937 !important;
        color: #e6edf3 !important;
        border-color: #4a5568 !important;
    }
    .stSuccess {
        border-left-color: #238636 !important;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# Sidebar
# =========================
with st.sidebar:
    st.markdown("""
    <div class="app-title">
        <span class="logo">📄</span>
        RAG <span class="highlight">Engine</span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">Chat with your documents</div>', unsafe_allow_html=True)

    st.divider()

    st.markdown("### 📤 Upload PDF")
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
        label_visibility="collapsed"
    )

    if uploaded_file:
        st.markdown(f"""
        <div class="uploaded-file-info">
            <strong>📄 {uploaded_file.name}</strong>
        </div>
        """, unsafe_allow_html=True)

        if st.button("⚡ Process PDF", key="process_pdf", use_container_width=True):
            os.makedirs("uploads", exist_ok=True)
            file_path = os.path.join("uploads", uploaded_file.name)
            with open(file_path, "wb") as file:
                file.write(uploaded_file.read())

            with st.spinner("🧠 RAG Engine is analyzing your document..."):
                ingest_pdf(file_path)

            st.session_state.current_pdf = uploaded_file.name
            st.session_state.pdf_processed = True
            st.success("✅ Document indexed and ready.")
            st.rerun()

    st.divider()

    if st.session_state.current_pdf:
        st.markdown("### 📊 Status")
        st.markdown(f"""
        <div class="status-container">
            <span class="status-badge">● Active</span>
            <p style="margin:0.5rem 0 0 0; font-size:0.9rem; color:#e6edf3;">
                <strong>📄 {st.session_state.current_pdf}</strong>
            </p>
            <p style="margin:0; font-size:0.8rem; color:#8b949e;">Single document mode</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("### 📊 Status")
        st.info("No document loaded yet. Upload a PDF above.")

    st.divider()

    if st.session_state.messages:
        if st.button("🗑️ Clear Chat History", key="clear_chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

# =========================
# Main Area
# =========================
st.markdown("""
<div style="margin-bottom:-0.25rem;">
    <span style="font-size:2.2rem; font-weight:600; color:#f0f6fc; letter-spacing:-0.5px;">
        RAG Engine
    </span>
</div>
""", unsafe_allow_html=True)
st.markdown('<p style="color:#8b949e; font-size:0.95rem; margin-top:0;">Upload a PDF and ask questions about it.</p>', unsafe_allow_html=True)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# =========================
# Chat Input
# =========================

prompt = st.chat_input(
    "Ask a question about your document...",
    disabled=(st.session_state.current_pdf is None)
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    if st.session_state.current_pdf is None:

        answer = (
            "⚠️ Please upload and process a PDF first."
        )

        with st.chat_message("assistant"):
            st.markdown(answer)

    else:

        with st.chat_message("assistant"):

            with st.spinner(
                "🧠 RAG Engine is thinking..."
            ):

                try:

                    answer = ask_question(
                        prompt
                    )

                except Exception as e:

                    print(e)

                    answer = (
                        "⚠️ AI service is temporarily unavailable. "
                        "Please try again later."
                    )

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
# Footer – Roger • 2026
st.markdown("""
<div class="footer">
    Roger • 2026
</div>
""", unsafe_allow_html=True)