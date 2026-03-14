# 🛍️ Offline Customer Support Chatbot
### Powered by Ollama + Llama 3.2 | Built for E-Commerce | 100% Private & Offline

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-green)
![Llama](https://img.shields.io/badge/Llama-3.2%203B-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📌 Overview

This project demonstrates how to build a **fully offline, privacy-first AI customer support chatbot** for a fictional e-commerce store called **Chic Boutique**, using Meta's Llama 3.2 model served locally via Ollama.

Unlike cloud-based solutions (OpenAI, Google), this chatbot runs **entirely on your local machine** — no customer data ever leaves your network. This makes it ideal for businesses operating under **GDPR, CCPA, or India's DPDP Act 2023**.

---

## 🎯 Project Goals

- ✅ Deploy a Large Language Model (LLM) locally using Ollama
- ✅ Build a Python-based chatbot client that communicates with the local LLM
- ✅ Compare **Zero-Shot** vs **One-Shot** prompt engineering techniques
- ✅ Evaluate model performance across 20 real e-commerce scenarios
- ✅ Document findings in a structured evaluation report

---

## 🏗️ System Architecture
```
+-----------------+       HTTP POST        +----------------+
|                 |  ------------------->  |                |
|   chatbot.py    |  /api/generate         |  Ollama Server |
|  (Python Script)|  <-------------------  |  localhost:    |
|                 |  JSON Response         |  11434         |
+-----------------+                        +----------------+
        |                                          |
        | Saves Results                    Runs Model
        v                                          v
+-----------------+                        +----------------+
|                 |                        |                |
| eval/results.md |                        | Llama 3.2 (3B) |
| (Markdown Log)  |                        | (Local Model)  |
|                 |                        |                |
+-----------------+                        +----------------+
```

---

## 📁 Project Structure
```
offline-chatbot/
│
├── 📂 prompts/
│   ├── zero_shot_template.txt    # Prompt with no examples
│   └── one_shot_template.txt     # Prompt with one example
│
├── 📂 eval/
│   └── results.md                # All responses + scores
│
├── 📄 chatbot.py                 # Main Python chatbot script
├── 📄 setup.md                   # Setup and installation guide
├── 📄 report.md                  # Analysis and findings report
└── 📄 README.md                  # Project documentation
```

---

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.8+ | Core programming language |
| Ollama | Local LLM server |
| Llama 3.2 3B | AI language model by Meta |
| Hugging Face Datasets | Ubuntu Dialogue Corpus source |
| requests | HTTP communication with Ollama API |

---

## 🚀 Quick Start

### Step 1 — Install Ollama
Download from [https://ollama.com/download](https://ollama.com/download) and install.

### Step 2 — Pull the Model
```cmd
ollama pull llama3.2:3b
```

### Step 3 — Clone the Repository
```cmd
git clone https://github.com/YOUR_USERNAME/offline-chatbot.git
cd offline-chatbot
```

### Step 4 — Set Up Python Environment
```cmd
python -m venv venv
venv\Scripts\activate
pip install requests datasets
```

### Step 5 — Run the Chatbot
```cmd
python chatbot.py
```

---

## 💬 How It Works

1. **Query Preparation** — 20 customer queries adapted from the Ubuntu Dialogue Corpus into e-commerce scenarios
2. **Prompt Construction** — Each query is inserted into either the Zero-Shot or One-Shot template
3. **API Call** — Python sends an HTTP POST request to the local Ollama server
4. **Inference** — Llama 3.2 generates a response locally on your machine
5. **Logging** — All responses are saved to `eval/results.md` with scores

---

## 🧪 Prompt Engineering

### Zero-Shot Prompting
The model receives only the role instructions and the customer query — no examples provided. The model must rely entirely on its training to generate an appropriate response.

### One-Shot Prompting
The model receives the role instructions, **one complete example** of an ideal query-response pair, and then the actual customer query. This guides the model's tone, format, and style.

---

## 📊 Evaluation Results Summary

| Prompting Method | Avg Relevance | Avg Coherence | Avg Helpfulness |
|-----------------|---------------|---------------|-----------------|
| Zero-Shot | 4.65 | 4.95 | 4.65 |
| One-Shot | 4.60 | 4.95 | 4.55 |

> Full results and scores available in `eval/results.md`

---

## 🔍 Key Findings

- **One-Shot prompting** produced more consistent tone and formatting
- **Zero-Shot prompting** occasionally gave more detailed step-by-step answers
- Both methods performed well on simple queries like shipping times and payment updates
- The model struggled with queries requiring real-time data (e.g., refund status, order tracking)
- Hallucination was observed when the model invented phone numbers and policies

---

## ⚠️ Limitations

| Limitation | Description |
|-----------|-------------|
| No real-time data | Cannot access live order, refund, or inventory data |
| Hallucination | Model may invent policies or contact details |
| Slow on CPU | Response time is 3-10 seconds per query on consumer hardware |
| No memory | Each query is independent — no conversation history |
| Model size | 3B parameter model is less capable than larger models |

---

## 🔮 Future Improvements

- 🔗 Add **RAG (Retrieval-Augmented Generation)** to feed real policy documents
- 🗄️ Connect to a **live order database** for real-time tracking
- 🌐 Build a **web UI** using Flask or Streamlit
- 🤖 Test larger models like **Llama 3.2 7B** for better accuracy
- 💬 Add **conversation history** for multi-turn support chats

---

## 📚 Dataset

Queries were adapted from the **Ubuntu Dialogue Corpus**
- Source: [rguo12/ubuntu_dialogue_corpus](https://huggingface.co/datasets/rguo12/ubuntu_dialogue_corpus)
- Version: v2.0
- Original technical support queries were rewritten as e-commerce scenarios

---

## 👨‍💻 Author

**Mohammad Riyaz**
Built as part of the Partnr Platform — Backend Development & Machine Learning Track

---

## 📜 License

This project is licensed under the MIT License.