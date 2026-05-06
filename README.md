# 📊 Annual Report RAG Analyzer

> ⚠️ **This project is built for educational purposes only. It is not intended to provide financial advice. Always consult a qualified financial advisor for investment decisions.**

An AI-powered annual report analyzer built using **Retrieval-Augmented Generation (RAG)** architecture. Upload any company's annual report PDF and ask questions about revenue, profit, risks, and strategy — powered by a free local AI model with zero API costs.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![ChromaDB](https://img.shields.io/badge/ChromaDB-latest-orange)
![Ollama](https://img.shields.io/badge/Ollama-Phi3-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Education](https://img.shields.io/badge/Purpose-Educational%20Only-red)

---

## 📸 What You Can Analyze

- `What is the total revenue for FY2023?`
- `What is the net profit growth?`
- `What are the key risk factors?`
- `Give me a full company summary`
- `What is the segment-wise revenue breakdown?`
- `What is the debt position of the company?`
- `What is the dividend per share?`
- `What is the future strategy?`

---

## 🧠 How It Works

```
Annual Report Data (PDF or pre-loaded)
            │
            ▼
   [ PyMuPDF — extract text ]
            │
            ▼
   [ Text chunker — 500 char chunks ]
            │
            ▼
   [ sentence-transformers — embed ]
            │
            ▼
   [ ChromaDB — store vectors on disk ]
            │
     User asks a question
            │
            ▼
   [ Embed query — same model ]
            │
            ▼
   [ ChromaDB — cosine similarity → top 6 chunks ]
            │
     (filtered by analysis mode category)
            │
            ▼
   [ Phi3 via Ollama — mode-specific prompt → answer ]
            │
            ▼
   [ Answer + Sources + Relevance scores → UI ]
```

### 4 Smart Analysis Modes
Each mode uses a different system prompt AND filters ChromaDB by category for better answers:

| Mode | System Prompt | Category Filter |
|------|-------------|----------------|
| General Q&A | Financial analyst | None |
| Revenue Analysis | Revenue analyst | financials |
| Profit Analysis | Profitability analyst | financials |
| Risk Factors | Risk analyst | risks |
| Auto Summary | Senior equity analyst | All (top 10 chunks) |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend API | FastAPI (Python) |
| Vector Database | ChromaDB |
| Embeddings | sentence-transformers `all-MiniLM-L6-v2` |
| PDF Parsing | PyMuPDF |
| LLM | Phi3 via Ollama (local, free) |
| Frontend | HTML, CSS, JavaScript |

---

## ✨ Features

- 📈 4 analysis modes — General, Revenue, Profit, Risk
- ✨ One-click Auto Summary of entire report
- 📄 PDF upload and ingestion from browser
- 🧠 Smart category-filtered retrieval per mode
- 💾 Persistent vector storage with ChromaDB
- 📊 Financial stats dashboard (Revenue, Profit, EBITDA, Market Cap)
- 🆓 100% free — runs entirely on local machine
- 🎨 Dark financial dashboard UI
- 🔌 REST API with FastAPI

---

## 📚 Pre-loaded Data

Comes with **Reliance Industries FY2023** sample data covering:

| Category | Topics |
|----------|--------|
| Company overview | Profile, business segments, employees |
| Financials | Revenue, profit, EBITDA, balance sheet, segment-wise |
| Key highlights | Jio, Retail, New Energy, O2C performance |
| Risk factors | Crude oil, regulatory, competition, debt, cybersecurity |
| Future outlook | Strategy, dividends, shareholder returns |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- [Ollama](https://ollama.com/download) installed

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/annual-report-rag.git
cd annual-report-rag
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download Phi3 model
```bash
ollama pull phi3
```

### 4. Start the server
```bash
# Windows (Command Prompt)
set OLLAMA_MODEL=phi3 && python -m uvicorn main:app --port 8001

# Mac/Linux
OLLAMA_MODEL=phi3 uvicorn main:app --port 8001
```

### 5. Open in browser
```
http://127.0.0.1:8001
```

---

## 📁 Project Structure

```
annual-report-rag/
├── main.py                ← FastAPI server & 5 API endpoints
├── requirements.txt       ← Python dependencies
├── app/
│   └── rag_engine.py      ← ChromaDB + embedding + PDF chunking
├── data/
│   └── report_data.py     ← Pre-loaded Reliance FY2023 data
└── static/
    └── index.html         ← Financial dashboard UI
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|---------|-------------|
| `GET` | `/` | Frontend UI |
| `GET` | `/health` | Health check + Ollama status |
| `GET` | `/stats` | Collection stats |
| `POST` | `/analyze` | RAG query with mode |
| `GET` | `/summary` | Auto-generate full summary |
| `POST` | `/upload-pdf` | Upload & ingest PDF |

### Example — Revenue Analysis
```bash
curl -X POST http://127.0.0.1:8001/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the segment-wise revenue?", "mode": "revenue"}'
```

### Example — Risk Analysis
```bash
curl -X POST http://127.0.0.1:8001/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the main risks?", "mode": "risk"}'
```

### Example — Auto Summary
```bash
curl http://127.0.0.1:8001/summary
```

---

## 📄 Upload Your Own Annual Report

1. Open the app at `http://127.0.0.1:8001`
2. Use the **Upload PDF** panel in the sidebar
3. Enter company name and year
4. Drop any annual report PDF
5. Click **Upload & Ingest**
6. PDF is chunked and immediately searchable!

---

## ➕ Adding More Data

Open `data/report_data.py` and add entries:

```python
{
    "id": "unique_id",
    "text": "Your financial data text here...",
    "metadata": {
        "category": "financials",   # financials / risks / highlights / overview / outlook
        "section": "revenue",
        "year": "2023"
    }
}
```

Delete `chroma_db/` folder and restart to re-ingest.

---

## 🔄 Switching Models

Change in `main.py`:
```python
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "phi3")
```

| Model | Size | Speed |
|-------|------|-------|
| `phi3` | 2GB | Fast ⚡ |
| `tinyllama` | 600MB | Very Fast ⚡⚡ |
| `llama3` | 4GB | Medium |
| `mistral` | 4GB | Medium |

---

## 📚 What I Learned

- End-to-end RAG pipeline implementation
- Category-filtered vector retrieval for smarter answers
- Mode-specific LLM prompting strategies
- PDF text extraction and chunking with PyMuPDF
- Building REST APIs with FastAPI including file upload
- Running local LLMs with Ollama at zero cost
- Financial dashboard UI design

---

## ⚠️ Disclaimer

This project is developed **for educational and learning purposes only**. The information provided by this system does **not constitute financial advice**. The answers generated may be incomplete or inaccurate. For any investment or financial decisions, always consult a **qualified financial advisor**. The developer is not responsible for any actions taken based on the information provided by this tool.

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgements

- [ChromaDB](https://www.trychroma.com/) — vector database
- [sentence-transformers](https://www.sbert.net/) — embeddings
- [Ollama](https://ollama.com/) — local LLM runner
- [FastAPI](https://fastapi.tiangolo.com/) — backend framework
- [PyMuPDF](https://pymupdf.readthedocs.io/) — PDF parsing
