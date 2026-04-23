from langchain_ollama import OllamaLLM

# connect to fast local model
llm = OllamaLLM(model="llama3.2:3b")

# STEP 1: user input
idea = input("Enter your business idea: ")

# STEP 2: structured prompt (THIS IS THE KEY UPGRADE)
prompt = f"""
You are a business analyst.

Analyze this business idea step by step:

Business Idea: {idea}

Provide:
1. Summary
2. Target audience
3. Profit potential
4. Risks
5. Final verdict (1-10 score)
"""

# STEP 3: run AI
response = llm.invoke(prompt)

# STEP 4: output
print("\n===== AI ANALYSIS =====\n")
print(response)
