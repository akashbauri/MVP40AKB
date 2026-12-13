# 🤖 40AKB

<div align="center">

### AI-Powered Financial Education Platform

**Making Financial Knowledge Simple, Trustworthy and Accessible for Every Indian.**

Learn • Grow • Prosper

</div>

---

# 📖 About 40AKB

40AKB PRIVATE LIMITED is a technology, education and financial literacy company focused on AI, software, digital learning and financial technology. Our business scope includes the seven objectives in our Memorandum of Association, together with stock market and banking education. This website is a financial education MVP; other services are business objectives and may be introduced subject to readiness and applicable approvals.

- **Financial Technology & Digital Lending:** Technology-enabled credit access, borrower onboarding and loan application support connecting individuals, students, gig workers and businesses with regulated lenders, subject to applicable laws and approvals.
- **Software Development & IT Services:** Websites, mobile apps, SaaS, cloud platforms, enterprise software, testing, integration, IT consultancy and technical support.
- **Artificial Intelligence & Automation:** AI, machine learning, AI agents, chatbots, data analytics, APIs and business and workflow automation.
- **Educational Technology & Digital Learning:** Online and offline learning, personalised education, AI teaching assistance, classes, assessments, doubt-solving and study materials.
- **Academic Coaching & Examination Preparation:** Tutoring and preparation for CBSE and other boards, JEE, NEET, NDA, SSC, Railway and other competitive examinations.
- **School Management Software & ERP Solutions:** School ERP, LMS, student information, attendance, admissions, fees, examinations and digital classroom solutions.
- **Research, Innovation & Supporting Activities:** Research, intellectual property, partnerships, technology development, licensing and supporting activities, subject to required approvals.
- **Stock Market Knowledge:** Educational resources on stocks, NSE/BSE, mutual funds, diversification and market risks; no personalised investment recommendations.
- **Banking Knowledge & Financial Literacy:** Education on bank accounts, deposits, digital payments, loans, budgeting and fraud prevention.

The platform combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), vector search, and multilingual AI to provide accurate educational answers from a curated financial knowledge base.

The project is designed especially for:

- 🎓 Students
- 🚜 Farmers
- 👨‍💼 Professionals
- 🏢 MSMEs
- 👨‍👩‍👧 Families
- 📈 First-Time Investors

---

# ✨ Features

## 🤖 AI Financial Assistant

- AI-powered financial chatbot
- Groq LLM Integration
- FastAPI Backend
- Streamlit Frontend
- Context-aware responses
- Educational financial guidance

---

## 📚 Financial Topics

- Banking
- Savings Accounts
- Fixed Deposits
- Recurring Deposits
- Mutual Funds
- SIP
- Stock Market
- Insurance
- Income Tax
- Loans
- MSME Schemes
- Government Schemes
- Digital Banking
- UPI
- Financial Planning

---

## 🌍 Multilingual Support

Supports:

- English
- Hindi
- Bengali

---

## 🧠 AI Technologies

- Retrieval-Augmented Generation (RAG)
- ChromaDB Vector Database
- Semantic Search
- PDF Knowledge Base
- Groq LLM
- Intelligent Context Retrieval

---

# 🏗️ Project Architecture

```
                User
                  │
                  ▼
      Streamlit Frontend
                  │
                  ▼
        FastAPI REST API
                  │
                  ▼
      Redis Cache Layer
                  │
                  ▼
        RAG Search Engine
                  │
         ┌────────┴────────┐
         │                 │
         ▼                 ▼
     ChromaDB         PDF Knowledge Base
         │
         ▼
      Groq LLM
         │
         ▼
   Financial Response
```

---

# ⚙️ Tech Stack

## Frontend

- Streamlit
- Python
- HTML
- CSS

## Backend

- FastAPI
- Uvicorn
- Pydantic

## AI

- Groq API
- Qwen 3.6 27B
- RAG Pipeline
- ChromaDB

## Database

- ChromaDB
- Redis

## Deployment

- Google Cloud Run (Backend)
- Streamlit Cloud (Frontend)

---

# 📂 Project Structure

```
40AKB/

│
├── app.py
├── pages/
├── assets/
├── styles/
├── requirements.txt
├── README.md
│
└── Backend (Separate Repository)
        │
        ├── app/
        ├── api/
        ├── services/
        ├── models/
        ├── database/
        ├── pdfs/
        └── chroma_db/
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/40akb-web.git
```

```
cd 40akb-web
```

Install packages

```bash
pip install -r requirements.txt
```

Run

```bash
streamlit run app.py
```

---

# 🔗 Backend

Backend Repository

```
FastAPI
```

Features

- REST API
- Redis Cache
- ChromaDB
- Groq LLM
- Whisper Support
- PDF RAG

---

# API Endpoint

```
POST /api/v1/chat
```

Request

```json
{
    "question":"What is SIP?"
}
```

Response

```json
{
    "user_speech_text":"What is SIP?",
    "detected_language":"English",
    "answer":"SIP stands for Systematic Investment Plan...",
    "source_type":"knowledge_base",
    "source_name":"PDF Knowledge Base"
}
```

---

# Future Roadmap

- Voice Assistant
- OCR
- PDF Upload
- Image Understanding
- Personalized Learning
- Financial Calculators
- Loan Recommendation
- Government Scheme Finder
- Portfolio Learning
- Mobile App
- Android Application
- iOS Application

---

# Security

- Input Validation
- Error Handling
- Cache Management
- Admin Authentication
- Protected Reindex Endpoint

---

# Performance

- Redis Cache
- FastAPI Async
- ChromaDB Search
- Optimized Prompt Engineering
- Vector Search

---

# Founder

## Akash Bauri

Founder, CEO, CTO & Founding AI Engineer

AI Engineer focused on

- Artificial Intelligence
- Machine Learning
- Generative AI
- LLMs
- RAG Systems
- AI Agents
- Intelligent Automation

---

# Mission

> Making Financial Knowledge Simple, Trustworthy and Accessible for Every Indian.

---

# License

This project is released under the MIT License.

---

# Acknowledgements

Special thanks to

- Groq
- FastAPI
- Streamlit
- ChromaDB
- Google Cloud Run
- Python Community

---

<div align="center">

## ⭐ If you like this project, don't forget to star the repository.

Made with ❤️ in India

40AKB

Learn • Grow • Prosper

</div>

## Voice input and microloans
Use AI Assistant > Speak your question > consent > record > transcribe > Ask AI. Requires internet and microphone permission on localhost or HTTPS. Microloan facilitation is subject to regulated lender approval.

## Streamlit Community Cloud deployment

Upload the extracted project contents to the GitHub repository root (not the ZIP). Select `app.py` as the main file in Streamlit Community Cloud. Dependencies are installed from `requirements.txt`.

Default API endpoint: `https://mvp-akb-263889382701.asia-south2.run.app/api/v1/chat`. The `/api/v1/chat` route and JSON contract are inherited from the previous frontend and must be verified against the deployed backend. Override in Streamlit app settings > Secrets with `API_URL = "https://your-service/your-chat-route"` if necessary. Cloud Run must permit requests from the frontend; private services can use the service account integration below. Do not expose credentials in GitHub.


### Private Cloud Run authentication
Create a dedicated service account, grant roles/run.invoker on mvp-akb, and create a JSON key only if your organization permits it. In Streamlit Secrets add a TOML table `[gcp_service_account]` containing the JSON key fields (type, project_id, private_key_id, private_key, client_email, client_id, token_uri). Use a TOML quoted string with escaped newlines for private_key. Never commit the key. The frontend obtains a Google ID token for the Cloud Run service URL. The API route and question/answer schema still require live verification.

## Logo, leadership and multilingual update
Uses supplied company logo and Deepak Bawri portrait. Answer language defaults to automatic, or choose a language. The existing API accepts a question string; language instructions are appended to that string. Backend compliance and language detection require live testing. Voice input uses a selected language and Google speech recognition with consent; availability varies by language. Requests allow 180 seconds for reading. Deploy by replacing files inside the existing 40AKB-streamlit-ready folder. Never commit service account credentials.
