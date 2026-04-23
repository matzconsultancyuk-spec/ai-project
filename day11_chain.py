from langchain_ollama import OllamaLLM

# connect to faster model
llm = OllamaLLM(model="llama3.2:3b")

topic = input("Enter topic: ")

response = llm.invoke(f"Explain {topic} in a simple way for a beginner")

print("\n--- AI RESPONSE ---\n")
print(response)
