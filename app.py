from pathlib import Path

import streamlit as st

from config import (
    CHAT_MODEL_NAME,
    DOCUMENTS_FOLDER,
    EMBEDDING_MODEL_NAME,
    SIMILARITY_THRESHOLD,
    TOP_K,
)
from src.rag_service import RAGService


st.set_page_config(
    page_title="Local RAG",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
        header[data-testid="stHeader"] {
            display: none;
        }

        [data-testid="collapsedControl"] {
            display: none;
        }

        #MainMenu {
            visibility: hidden;
        }

        footer {
            visibility: hidden;
        }

        .stApp {
            background:
                radial-gradient(
                    circle at 15% 10%,
                    rgba(99, 102, 241, 0.09),
                    transparent 27%
                ),
                radial-gradient(
                    circle at 85% 15%,
                    rgba(14, 165, 233, 0.06),
                    transparent 25%
                ),
                #f8fafc;
        }

        .block-container {
            max-width: 1000px;
            padding-top: 4rem;
            padding-bottom: 4rem;
        }

        [data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.90);
            border-right: 1px solid #e2e8f0;
        }

        [data-testid="stSidebar"] > div:first-child {
            padding-top: 2rem;
        }

        .sidebar-title {
            font-size: 1.35rem;
            font-weight: 750;
            color: #0f172a;
            margin-bottom: 0.15rem;
        }

        .sidebar-subtitle {
            color: #94a3b8;
            font-size: 0.82rem;
            margin-bottom: 1.5rem;
        }

        .ready-box {
            display: flex;
            align-items: center;
            gap: 0.55rem;
            background: #f0fdf4;
            border: 1px solid #bbf7d0;
            color: #166534;
            border-radius: 12px;
            padding: 0.75rem 0.85rem;
            margin-bottom: 1.4rem;
            font-size: 0.86rem;
            font-weight: 600;
        }

        .ready-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #22c55e;
        }

        .sidebar-section {
            color: #64748b;
            font-size: 0.72rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-top: 1.3rem;
            margin-bottom: 0.55rem;
        }

        .info-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 0.8rem 0.9rem;
            margin-bottom: 0.65rem;
        }

        .info-label {
            color: #94a3b8;
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .info-value {
            color: #334155;
            font-size: 0.84rem;
            font-weight: 600;
            margin-top: 0.2rem;
        }

        .document-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 11px;
            padding: 0.72rem 0.85rem;
            margin-bottom: 0.55rem;
            color: #334155;
            font-size: 0.84rem;
        }

        .page-label {
            color: #6366f1;
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.11em;
            margin-bottom: 0.8rem;
        }

        .page-title {
            color: #0f172a;
            font-size: 3rem;
            font-weight: 760;
            letter-spacing: -0.045em;
            line-height: 1.05;
            margin-bottom: 0.55rem;
        }

        .page-subtitle {
            color: #64748b;
            font-size: 1rem;
            margin-bottom: 2.6rem;
        }

        .section-title {
            color: #475569;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-top: 0.8rem;
            margin-bottom: 0.5rem;
        }

        div[data-testid="stTextArea"] textarea {
            border-radius: 15px;
            min-height: 125px;
            border: 1px solid #dbe3ef;
        }

        div[data-testid="stTextArea"] textarea:focus {
            border-color: #818cf8;
            box-shadow: 0 0 0 1px #818cf8;
        }

        div.stButton > button {
            border-radius: 12px;
            min-height: 46px;
            font-weight: 650;
            border: none;
            background: #4f46e5;
            color: white;
        }

        div.stButton > button:hover {
            background: #4338ca;
            color: white;
        }

        .answer-card {
            background: rgba(255, 255, 255, 0.93);
            border: 1px solid #e2e8f0;
            border-radius: 17px;
            padding: 1.45rem 1.55rem;
            margin-top: 0.5rem;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.05);
        }

        .answer-label {
            color: #6366f1;
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.7rem;
        }

        .answer-text {
            color: #1e293b;
            font-size: 1rem;
            line-height: 1.75;
            white-space: pre-wrap;
        }

        .pipeline {
            color: #94a3b8;
            font-size: 0.78rem;
            margin-top: 3rem;
            text-align: center;
            letter-spacing: 0.02em;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_rag_service():
    service = RAGService()
    service.initialize()
    return service


def get_pdf_files():
    documents_path = Path(DOCUMENTS_FOLDER)

    if not documents_path.exists():
        return []

    return sorted(documents_path.glob("*.pdf"))


with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-title">✦ Local RAG</div>
        <div class="sidebar-subtitle">
            Microsoft Foundry Local
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="ready-box">
            <span class="ready-dot"></span>
            Sistem Hazır
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-section">İndekslenen Belgeler</div>',
        unsafe_allow_html=True,
    )

    pdf_files = get_pdf_files()

    if pdf_files:
        for pdf_file in pdf_files:
            st.markdown(
                f"""
                <div class="document-card">
                    📄 {pdf_file.name}
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.caption("PDF bulunamadı.")

    st.markdown(
        '<div class="sidebar-section">Model Bilgileri</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="info-card">
            <div class="info-label">Chat Model</div>
            <div class="info-value">{CHAT_MODEL_NAME}</div>
        </div>

        <div class="info-card">
            <div class="info-label">Embedding Model</div>
            <div class="info-value">{EMBEDDING_MODEL_NAME}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-section">Retrieval</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="info-card">
            <div class="info-label">Top-K</div>
            <div class="info-value">{TOP_K}</div>
        </div>

        <div class="info-card">
            <div class="info-label">Threshold</div>
            <div class="info-value">{SIMILARITY_THRESHOLD}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <div class="page-label">
        Microsoft Foundry Local
    </div>

    <div class="page-title">
        Local RAG
    </div>

    <div class="page-subtitle">
        Yerel Belge Soru-Cevap Sistemi
    </div>
    """,
    unsafe_allow_html=True,
)


try:
    rag_service = load_rag_service()

    st.markdown(
        '<div class="section-title">Soru</div>',
        unsafe_allow_html=True,
    )

    question = st.text_area(
        "Soru",
        placeholder="Örneğin: Turing Testi nedir?",
        label_visibility="collapsed",
    )

    spacer, button_column = st.columns([5, 1])

    with button_column:
        ask_button = st.button(
            "Sor  →",
            type="primary",
            use_container_width=True,
        )

    if ask_button:
        if not question.strip():
            st.warning("Lütfen önce bir soru yazın.")
        else:
            with st.spinner("Belgeler taranıyor ve yanıt oluşturuluyor..."):
                try:
                    answer = rag_service.answer(question)

                    st.markdown(
                        '<div class="section-title">Yanıt</div>',
                        unsafe_allow_html=True,
                    )

                    st.markdown(
                        f"""
                        <div class="answer-card">
                            <div class="answer-label">✦ Yanıt</div>
                            <div class="answer-text">{answer}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                except Exception as error:
                    st.error(
                        f"Soru cevaplanırken hata oluştu: {error}"
                    )

except Exception as error:
    st.error(
        f"RAG sistemi başlatılamadı: {error}"
    )

    st.info(
        "Belgelerin daha önce indekslendiğinden emin olun. "
        "Gerekirse terminalde `python index_documents.py` çalıştırın."
    )


st.markdown(
    """
    <div class="pipeline">
        Documents → Embeddings → Retrieval → Local LLM
    </div>
    """,
    unsafe_allow_html=True,
)