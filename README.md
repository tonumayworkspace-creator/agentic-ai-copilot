
# 🤖 Agentic AI Copilot  
### Agentic AI System using LangGraph | LLMs | Tool Calling | Vector Memory | FastAPI | Streamlit

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Agentic AI](https://img.shields.io/badge/Agentic_AI-LangGraph-purple)
![GenAI](https://img.shields.io/badge/GenAI-LLMs-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-success)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-ff4b4b)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Database-yellow)
![Status](https://img.shields.io/badge/Status-Production_Ready-brightgreen)

---

## 🚀 Project Summary

**Agentic AI Copilot** is a production-grade **Agentic AI system** built with **LangGraph** that demonstrates how modern **LLM-powered autonomous agents** are designed, orchestrated, and deployed.

The system uses a **Planner–Executor architecture**, integrates **tool calling**, supports **persistent & vector memory**, and includes a **runtime OpenAI toggle** to ensure reliability even when APIs or quotas fail.

---

## 🧠 Agentic Architecture

User Goal → Planner Agent → Executor Agent → Tool Execution → Memory (JSON + FAISS)

### Concepts Demonstrated
- Planner–Executor agents  
- LangGraph orchestration  
- Tool-augmented LLM workflows  
- Memory persistence & semantic recall  
- Fault-tolerant AI design  

---

## ✨ Key Features

- LangGraph-based Agentic AI
- Autonomous planning & execution
- LLM reasoning (OpenAI – optional)
- Python tool execution
- JSON + FAISS vector memory
- Runtime OpenAI enable/disable
- FastAPI backend
- Streamlit frontend

---

## 🛠️ Tech Stack

- **Agent Framework:** LangGraph  
- **LLMs:** OpenAI (GPT-4o-mini, optional)  
- **Backend:** FastAPI  
- **Frontend:** Streamlit  
- **Vector DB:** FAISS  
- **Language:** Python  

---

## ⚙️ Setup

```bash
git clone https://github.com/tonumayworkspace-creator/agentic-ai-copilot.git
cd agentic-ai-copilot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🔐 OpenAI Toggle

.env
```
USE_OPENAI=false
OPENAI_API_KEY=your_key_here
```

Switch to `true` anytime without code changes.

---

## ▶️ Run

Backend:
```bash
uvicorn backend.main:app --reload
```

Frontend:
```bash
streamlit run frontend/app.py
```

---

## 🧪 Example

Input:
```
Create numbers from 1 to 5 and calculate their sum
```

Output:
```json
{"numbers":[1,2,3,4,5],"result":15}
```

---

## 👤 Author

**Tonumay Bhattacharya**  
AI Engineer | Agentic AI | GenAI  

GitHub: https://github.com/tonumayworkspace-creator  
LinkedIn: https://linkedin.com/in/tonumay
