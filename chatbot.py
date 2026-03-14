import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# Queries adapted from Ubuntu Dialogue Corpus
queries_raw = [
    ("My wifi driver is not working after the latest update.", "My discount code is not working at checkout."),
    ("How do I check the logs for the apache server?", "How do I track the shipping status of my recent order?"),
    ("I accidentally ran two instances of the same process.", "I accidentally placed a duplicate order, how do I cancel one?"),
    ("How do I change the default gateway on my network?", "How do I change my delivery address after placing an order?"),
    ("My system says the file was copied but I cannot find it.", "My package says delivered but I never received it."),
    ("How do I fix a corrupted file after a bad download?", "How do I return a product that arrived damaged?"),
    ("Can I install a 64-bit package on a 32-bit system?", "Can I exchange a product for a different size?"),
    ("My sudo access has been revoked and I cannot run commands.", "My account is locked and I cannot log in."),
    ("How do I update my SSH key on the server?", "How do I update my payment method on my account?"),
    ("I was billed twice for the same cloud server instance.", "I was charged twice for the same order."),
    ("How long does it take to compile the Linux kernel?", "How long does standard shipping usually take?"),
    ("Can I run two versions of Python on the same machine?", "Can I apply two discount codes on the same order?"),
    ("How do I completely remove Ubuntu and all its files?", "How do I delete my account permanently?"),
    ("My cron job has been stuck running for 3 days.", "My order has been stuck in processing for 3 days."),
    ("How do I add a comment to a bash script?", "How do I write a review for a product I purchased?"),
    ("I received the wrong version of the package I installed.", "I received the wrong item in my order."),
    ("How do I check if a package is available in my distro?", "How do I check if a product is available in my size?"),
    ("Can I modify a running cron job without restarting it?", "Can I change my order after it has been confirmed?"),
    ("How do I reach the Ubuntu IRC support channel urgently?", "How do I contact customer support for urgent issues?"),
    ("My payment for the VPS server has not been processed yet.", "My refund has not been credited to my account yet."),
]

queries = [adapted for _, adapted in queries_raw]

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def load_template(filepath):
    with open(filepath, "r") as f:
        return f.read()

def print_separator():
    print("\n" + "="*60)

def main():
    zero_shot_template = load_template("prompts/zero_shot_template.txt")
    one_shot_template = load_template("prompts/one_shot_template.txt")

    os.makedirs("eval", exist_ok=True)

    print("\n")
    print("="*60)
    print("   🛍️  CHIC BOUTIQUE - Customer Support Chatbot")
    print("   Offline AI powered by Ollama + Llama 3.2")
    print("="*60)

    with open("eval/results.md", "w", encoding="utf-8") as f:
        f.write("# Evaluation Results\n\n")
        f.write("## Scoring Rubric\n")
        f.write("- **Relevance (1-5):** How well the response addresses the query\n")
        f.write("- **Coherence (1-5):** Grammar and readability\n")
        f.write("- **Helpfulness (1-5):** How useful and actionable the response is\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---------|---------------|-----------------|----------|-----------------|-----------------|------------------|\n")

        for i, query in enumerate(queries, 1):
            print_separator()
            print(f"  📌 Query {i}/20")
            print(f"  ❓ Customer: {query}")
            print("-"*60)

            # Zero-shot
            zero_prompt = zero_shot_template.replace('"{query}"', f'"{query}"')
            print("  ⏳ Getting Zero-Shot response...")
            zero_response = query_ollama(zero_prompt)
            print(f"\n  🤖 ZERO-SHOT RESPONSE:")
            print(f"  {zero_response}")

            print("-"*60)

            # One-shot
            one_prompt = one_shot_template.replace('"{query}"', f'"{query}"')
            print("  ⏳ Getting One-Shot response...")
            one_response = query_ollama(one_prompt)
            print(f"\n  🎯 ONE-SHOT RESPONSE:")
            print(f"  {one_response}")

            # Save to file
            zero_clean = zero_response.replace("|", "-").replace("\n", " ")
            one_clean = one_response.replace("|", "-").replace("\n", " ")
            f.write(f"| {i} | {query} | Zero-Shot | {zero_clean} | | | |\n")
            f.write(f"| {i} | {query} | One-Shot | {one_clean} | | | |\n")

    print_separator()
    print("\n  ✅ ALL 20 QUERIES COMPLETED!")
    print("  📁 Results saved to eval/results.md")
    print("  👉 Open results.md and fill in the scores")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()