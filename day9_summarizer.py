import requests

def summarize(text):
    prompt = f"""
You are a professional summarization assistant.

Task:
Summarize the text below in a clear and structured format.

Rules:
- Give 5 bullet points maximum
- Keep it simple and precise
- Do not add extra information
- Focus only on key meaning

Text:
{text}
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
               "model": "llama3.2:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        return response.json()["response"]

    except requests.exceptions.Timeout:
        return "❌ Request timed out. Try a smaller input or faster model."
    except Exception as e:
        return f"❌ Error: {str(e)}"


print("\n🧠 AI TEXT SUMMARIZER\n")
print("Paste your paragraph below:\n")

user_text = input()

print("\n⏳ Processing...\n")

summary = summarize(user_text)

print("\n--- SUMMARY ---\n")
print(summary)
