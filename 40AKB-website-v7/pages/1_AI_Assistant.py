"""
40AKB - AI Financial Assistant Page
Filename: pages/1_AI_Assistant.py
Role: Senior Streamlit UI/UX & AI Product Frontend
Design Language: Luxury Black & Metallic Gold Glassmorphism (Mapped to styles/custom.css)
"""

import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

def asset(relative):
    return str(BASE_DIR / relative)

import sys
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import requests
import os
import time
import html
from google.oauth2 import service_account
from google.auth.transport.requests import Request

# ==========================================
# BACKEND CONFIGURATION
# ==========================================
API_URL = os.getenv("API_URL", "https://mvp-akb-263889382701.asia-south2.run.app/api/v1/chat")
# Streamlit Cloud secrets can override the full endpoint.
try:
    API_URL = st.secrets.get("API_URL", API_URL)
except (FileNotFoundError, st.errors.StreamlitSecretNotFoundError):
    pass

def backend_headers():
    """Authenticate to private Cloud Run when service account secrets are configured."""
    try:
        info = st.secrets.get("gcp_service_account")
    except (FileNotFoundError, st.errors.StreamlitSecretNotFoundError):
        info = None
    if not info:
        return {}
    audience = "https://mvp-akb-263889382701.asia-south2.run.app"
    credentials = service_account.IDTokenCredentials.from_service_account_info(
        dict(info), target_audience=audience
    )
    credentials.refresh(Request())
    return {"Authorization": "Bearer " + credentials.token}


# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Financial Assistant | 40AKB",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

css = BASE_DIR / "styles/custom.css"
if css.is_file():
    st.markdown("<style>" + css.read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)



# --- HELPERS & STATE INITIALIZATION ---
def initialize_session_state():
    """Initializes the chat history state if not already existing."""
    if "chat_history" not in st.session_state:
        # Default welcoming system message
        st.session_state.chat_history = [
            {
                "role": "ai",
                "message": (
                    "Welcome to 40AKB! I'm your AI Financial Assistant. "
                    "Ask me anything about banking, stock markets, personal finance, "
                    "loans, insurance, taxes, or government schemes. I'll explain everything in simple language."
                )
            }
        ]
    if "chat_input_val" not in st.session_state:
        st.session_state.chat_input_val = ""


def handle_send_message(user_query: str):

    if not user_query.strip():
        return

    st.session_state.chat_history.append(
        {
            "role": "user",
            "message": user_query
        }
    )

    preferred = st.session_state.get("reply_language", "Auto (same as question)")
    # Detect native-script questions locally; let the backend interpret romanized text.
    from language_support import detect_language, build_question
    requested_language = detect_language(user_query) if preferred == "Auto (same as question)" else preferred
    backend_question = build_question(user_query, requested_language)
    detected = None
    try:

        response = requests.post(
            API_URL,
            headers=backend_headers(),
            json={
                "question": backend_question
            },
            timeout=(15, 240)
        )

        if response.status_code == 200:

            data = response.json()

            detected = data.get("detected_language")
            ai_response = data.get("answer") if data.get("success", True) else None
            if not ai_response:
                ai_response = "The backend did not return an answer. Please try again."
            else:
                st.session_state.last_api_success = True

        else:

            ai_response = ("Backend access denied. Configure a Cloud Run Invoker service account in Streamlit Secrets." if response.status_code in (401, 403) else f"Backend Error: {response.status_code}. Check the API endpoint and server logs.")

    except requests.exceptions.Timeout:
        ai_response = "The AI server took too long to respond (240-second read timeout). Please try again later. No automatic retry was sent."
    except requests.exceptions.RequestException:
        ai_response = "Unable to reach the AI server. Please try again later."
    except Exception:
        ai_response = "Backend response or authentication failed. Check server configuration."

    st.session_state.chat_history.append(
        {
            "role": "ai",
            "message": ai_response,
            "language": detected,
            "requested_language": requested_language
        }
    )

    st.session_state.chat_input_val = ""


# Initialize state elements
initialize_session_state()


# --- 9. SIDEBAR INFORMATION ---
with st.sidebar:
    if Path(asset("assets/logo.png")).is_file():
        st.image(asset("assets/logo.png"), use_container_width=True)
    else:
        st.markdown("### 40AKB")
    st.markdown("🤖 **AI Assistant Panel**")
    st.markdown("---")
    
    # Technical Architecture Details (Reflecting target state)
    st.markdown("**System Architecture Overview**")
    st.info("💡 Status: API responded in this session" if st.session_state.get("last_api_success") else "💡 Status: Backend configured; awaiting successful request")
    
    # Metadata Key-Values
    st.markdown(
        """
        | Component | Environment |
        | :--- | :--- |
        | **Backend** | `Google Cloud Run` |
        | **User Auth** | `Supabase (Future)` |
        | **Gateway** | `FastAPI` |
        | **LLM Engine** | `Cloud Run AI service` |
        | **LLM Orchestrator** | `Backend managed` |
        | **Vector DB** | `Backend configuration unverified` |
        """
    )
    st.markdown("---")
    st.markdown("<small>Designed for absolute financial clarity.</small>", unsafe_allow_html=True)


# --- 1. TOP HERO SECTION ---
st.markdown(
    """
    <div class="hero-container">
        <h1>🤖 AI Financial Assistant</h1>
        <p style="color: #B0B0B0; font-size: 1.15rem; margin-top: -0.5rem;">
            Ask questions about banking, investments, loans, insurance, taxes, and government schemes in simple language.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# Premium Information Card explaining project status
st.markdown(
    """
    <div class="premium-card">
        <h4 style="color: #D4AF37; margin-bottom: 0.5rem;">ℹ️ Connected Assistant</h4>
        <p style="color: #FFFFFF; margin: 0; line-height: 1.6;">
            <strong>40AKB AI Assistant</strong> helps users understand financial concepts in simple, jargon-free language. 
            This interface is connected to our FastAPI backend configured for Google Cloud Run with multilingual response instructions.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --- 2. QUICK QUESTION CARDS ---
st.markdown("### 💡 Quick Starters")
st.write("Click any sample card below to auto-populate the AI input field and start learning instantly:")

quick_questions = [
    ("💳 Credit", "How to improve CIBIL Score?"),
    ("📈 Wealth", "Explain SIP."),
    ("🏦 Banking", "What is a Savings Account?"),
    ("⚡ UPI", "What is UPI?"),
    ("💰 Deposits", "Difference between FD and RD?"),
    ("📊 Funds", "What is a Mutual Fund?"),
    ("🎓 Loans", "How do Education Loans work?"),
    ("🚀 Investing", "How to start investing?")
]

# Layout quick cards in columns
cols = st.columns(4)
for i, (category, question) in enumerate(quick_questions):
    col_idx = i % 4
    with cols[col_idx]:
        # Utilizing predefined custom.css class 'grid-card'
        card_html = f"""
        <div class="grid-card" style="cursor: pointer; min-height: 110px !important; padding: 1.25rem !important; margin-bottom: 1rem;">
            <div class="stat-label" style="text-align: left; color: #D4AF37;">{category}</div>
            <div style="font-family: 'Inter', sans-serif; font-size: 0.95rem; font-weight: 500; color: #FFFFFF; margin-top: 0.25rem;">
                {question}
            </div>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)
        # Unique key identifier for Streamlit button to intercept click
        if st.button(f"Ask: {category}", key=f"btn_{i}", use_container_width=True):
            st.session_state.chat_input_val = question
            st.rerun()


# --- 3. CHAT INTERFACE & 4. INPUT AREA ---
st.markdown("---")
st.markdown("### 💬 Interactive Chat Studio")
LANGUAGES = {"English": "en-IN", "Hindi": "hi-IN", "Bengali": "bn-IN"}
st.selectbox("Answer language", ["Auto (same as question)", *LANGUAGES], key="reply_language")
st.caption("Ask in English, हिंदी or বাংলা. Auto mode detects the question language; select a language to override it. For voice input, select the spoken language.")

# Container for Chat Streams
chat_container = st.container()

with chat_container:
    # Render all historic system/user/ai bubbles
    for chat in st.session_state.chat_history:
        if chat["role"] == "user":
            st.markdown(
                f"""
                <div style="display: flex; justify-content: flex-end; margin-bottom: 1rem;">
                    <div style="background: rgba(212, 175, 55, 0.15); border: 1px solid rgba(212, 175, 55, 0.3); 
                                padding: 1rem; border-radius: 16px 16px 4px 16px; max-width: 75%; color: #FFFFFF;">
                        <strong style="color: #F4C430;">You</strong><br/>{html.escape(str(chat['message']))}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            with st.chat_message("assistant"):
                st.markdown("**40AKB AI Expert**")
                if chat.get("requested_language"):
                    st.caption("Requested answer language: " + chat["requested_language"])
                if chat.get("language"):
                    st.caption("Backend detected: " + str(chat["language"]))
                st.markdown(str(chat["message"]))

st.markdown("<br/>", unsafe_allow_html=True)

import speech_recognition as sr
if st.session_state.pop("clear_question", False):
    st.session_state.main_chat_input = ""
if st.session_state.chat_input_val:
    st.session_state.main_chat_input = st.session_state.chat_input_val
    st.session_state.chat_input_val = ""
with st.expander("🎤 Speak your question"):
    language = st.selectbox("Spoken language", list(LANGUAGES))
    consent = st.checkbox("Allow Google speech transcription. Do not record sensitive information.")
    recording = st.audio_input("Record your question", disabled=not consent)
    if st.button("Transcribe", disabled=not (consent and recording is not None)):
        try:
            recognizer = sr.Recognizer()
            recognizer.operation_timeout = 30
            recording.seek(0)
            with sr.AudioFile(recording) as source:
                audio = recognizer.record(source)
            st.session_state.main_chat_input = recognizer.recognize_google(audio, language=LANGUAGES[language])
            st.success("Review your question below before sending.")
        except Exception as exc:
            st.error("Transcription unavailable. Please try again or type your question.")
with st.form("question_form"):
    user_input = st.text_input("Your question", key="main_chat_input")
    submit_clicked = st.form_submit_button("Ask AI")
if submit_clicked and user_input.strip():
    with st.spinner("40AKB AI is preparing your answer…"):
        handle_send_message(user_input)
    st.session_state.clear_question = True
    st.rerun()

# --- 6. SUGGESTED TOPICS ---
st.markdown("### 🏷️ Explore More Topics")
suggested_topics = [
    "Banking", "Stock Market", "Insurance", "Personal Finance", 
    "Mutual Funds", "Loans", "Microloans", "MSME", "Government Schemes", 
    "Income Tax", "Digital Banking", "UPI", "Financial Planning"
]

# Rendering using predetermined premium CSS styling class: 'pill-badge'
pill_container_html = "<div style='margin-bottom: 2rem;'>"
for topic in suggested_topics:
    pill_container_html += f'<span class="pill-badge">{topic}</span>'
pill_container_html += "</div>"
st.markdown(pill_container_html, unsafe_allow_html=True)


# --- 7. IMPORTANT NOTICE ---
st.markdown(
    """
    <div class="premium-card" style="border-left: 4px solid #F4C430; background: rgba(26, 29, 36, 0.8);">
        <h5 style="color: #F4C430; margin-top: 0; margin-bottom: 0.5rem;">⚠️ IMPORTANT EDUCATIONAL DISCLAIMER</h5>
        <p style="color: #B0B0B0; font-size: 0.9rem; line-height: 1.5; margin: 0;">
            40AKB provides financial education for informational and knowledge purposes only. 
            It does not constitute personalized investment, legal, statutory or tax advice. 
            Always verify crucial financial actions or statutory decisions with qualified professional advisors.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --- 8. FUTURE FEATURES ---
st.markdown("<br/>", unsafe_allow_html=True)
st.markdown("### 🚀 Future Envisioned AI Suite")

future_cols = st.columns(3)

with future_cols[0]:
    st.markdown(
        """
        <div class="grid-card">
            <div class="grid-icon">🎙️</div>
            <div class="grid-title">Voice Assistant</div>
            <div class="grid-desc">Record and transcribe your question before sending.</div>
            <div class="pill-badge" style="margin: 8px 0 0 0; text-align: center; border-color: #D4AF37;">Voice input available</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with future_cols[1]:
    st.markdown(
        """
        <div class="grid-card">
            <div class="grid-icon">📄</div>
            <div class="grid-title">Document Parsing</div>
            <div class="grid-desc">Upload financial sheets, tax forms, or company reports for instant semantic breakdown.</div>
            <div class="pill-badge" style="margin: 8px 0 0 0; text-align: center; border-color: #D4AF37;">Coming Soon</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with future_cols[2]:
    st.markdown(
        """
        <div class="grid-card">
            <div class="grid-icon">🌐</div>
            <div class="grid-title">Multi-lingual AI</div>
            <div class="grid-desc">Access high-quality financial education in your preferred regional dialect dynamically.</div>
            <div style="margin-top: 10px; display: flex; gap: 5px; flex-wrap: wrap;">
                <span class="pill-badge" style="margin: 0; font-size: 0.75rem; padding: 4px 10px;">English</span>
                <span class="pill-badge" style="margin: 0; font-size: 0.75rem; padding: 4px 10px;">Hindi</span>
                <span class="pill-badge" style="margin: 0; font-size: 0.75rem; padding: 4px 10px;">Bengali</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --- 10. CUSTOM FOOTER ---
st.markdown(
    """
    <div class="custom-footer">
        <h4>40AKB</h4>
        <p style="color: #D4AF37; margin-bottom: 0.75rem; font-weight: 500; letter-spacing: 0.15em;">
            LEARN • GROW • PROSPER
        </p>
        <p style="font-size: 0.85rem; color: #808080;">
            AI Powered Financial Education Platform<br/>
            Copyright © 2026 40AKB. All rights reserved.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
