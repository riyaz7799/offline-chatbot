# Setup Guide

## Prerequisites
- Windows OS
- Python 3.8+
- Ollama installed

## Steps

### 1. Install Ollama
Download from https://ollama.com/download and install.

### 2. Pull the Model
```cmd
ollama pull llama3.2:3b
```

### 3. Clone/Open Project
```cmd
cd offline-chatbot
```

### 4. Activate Virtual Environment
```cmd
venv\Scripts\activate
```

### 5. Install Dependencies
```cmd
pip install requests datasets
```

### 6. Run the Chatbot
Make sure Ollama is running, then:
```cmd
python chatbot.py
```

### 7. Check Results
Open `eval/results.md` to see all responses and fill in scores.