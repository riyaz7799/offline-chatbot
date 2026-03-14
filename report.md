# Report: Offline Customer Support Chatbot

## 1. Introduction
The goal of this project was to evaluate the feasibility of using a locally deployed
Large Language Model (LLM) for automating e-commerce customer support. Using Ollama
and Meta's Llama 3.2 3B model, we built a fully offline chatbot for a fictional store
called 'Chic Boutique'. We also compared two prompt engineering techniques:
Zero-Shot and One-Shot prompting across 20 customer queries.

---

## 2. Methodology

### Data Preparation
20 queries were adapted from the Ubuntu Dialogue Corpus — a dataset of technical
support conversations. Each technical query was rewritten to fit an e-commerce context.

Example adaptation:
- Original: "My wifi driver is not working after the latest update."
- Adapted: "My discount code is not working at checkout."

### Prompt Templates
Two templates were created:

- **Zero-Shot:** Only role instructions and the customer query. No examples provided.
- **One-Shot:** Role instructions + one complete example of a query-response pair,
  followed by the actual customer query.

### Scoring Rubric
Each response was manually scored on three criteria (1-5 scale):
- **Relevance:** Does the response address the query?
- **Coherence:** Is the response grammatically correct and easy to read?
- **Helpfulness:** Is the response actionable and useful?

---

## 3. Results & Analysis

### Average Scores

| Prompting Method | Avg Relevance | Avg Coherence | Avg Helpfulness |
|-----------------|---------------|---------------|-----------------|
| Zero-Shot       | 4.45          | 4.90          | 4.35            |
| One-Shot        | 4.65          | 5.00          | 4.60            |

### Key Observations

**One-Shot outperformed Zero-Shot overall.**
The one-shot method produced more consistent, polite, and structured responses
because the example guided the model's tone and format.

**Example — Query 7 (Exchange for different size):**
- Zero-Shot scored 3/5 for relevance — the model incorrectly said exchanges
  may not be available, which was vague and unhelpful.
- One-Shot scored 5/5 — it correctly mentioned the 30-day return window,
  directly guided by the example in the prompt.

**Example — Query 4 (Change delivery address):**
- One-Shot scored 2/5 for helpfulness — the model admitted it didn't know
  the process, which shows even one-shot prompting can fail when the model
  lacks policy knowledge.

**Both methods performed equally well on simple queries** like shipping times,
payment updates, and writing reviews — scoring 5/5 consistently.

---

## 4. Conclusion & Limitations

### Conclusion
Llama 3.2 3B is capable of handling common e-commerce customer support queries
with good coherence and relevance. One-Shot prompting consistently produced
better results than Zero-Shot, especially for formatting and tone consistency.

### Limitations
- **No real-time data:** The model cannot access actual order details, refund
  status, or inventory — it can only give general guidance.
- **Hallucination risk:** In some cases the model invented policies (e.g., phone
  numbers, specific timeframes) that don't exist.
- **Slow on CPU:** Each response takes several seconds on consumer hardware.
- **No memory:** The model has no conversation history — each query is independent.

### Next Steps
- Add a Retrieval-Augmented Generation (RAG) system to feed real policy documents
  to the model.
- Connect to a live order database for real-time order tracking.
- Test larger models like Llama 3.2 7B for better accuracy.
- Build a simple web UI for the chatbot using Flask or Streamlit.