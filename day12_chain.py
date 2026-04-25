"""Business-idea analysis using a local Ollama model."""

from datetime import datetime

from langchain_ollama import OllamaLLM

MODEL_NAME = "llama3.2:3b"
ANALYST_ROLE = "You are a business analyst."
BORDER = "=" * 72


def build_prompt(idea: str) -> str:
    """Create a structured analysis prompt for the language model."""
    return f"""
{ANALYST_ROLE}

Analyze this business idea step by step:

Business Idea: {idea}

Provide:
1. Summary
2. Target audience
3. Profit potential
4. Risks
5. Final verdict (1-10 score)
""".strip()


def analyze_idea(idea: str) -> str:
    """Run analysis for a business idea and return the model response."""
    try:
        llm = OllamaLLM(model=MODEL_NAME)
        prompt = build_prompt(idea)
        return llm.invoke(prompt)
    except Exception as exc:
        raise RuntimeError(
            "Unable to generate analysis. Ensure Ollama is running and the model "
            f"'{MODEL_NAME}' is available."
        ) from exc


def print_report(idea: str, response: str) -> None:
    """Print a formatted analysis report."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print()
    print(BORDER)
    print("BUSINESS IDEA ANALYSIS REPORT")
    print(BORDER)
    print(f"Generated at: {timestamp}")
    print(f"Model:        {MODEL_NAME}")
    print("-" * 72)
    print("IDEA")
    print(idea)
    print("-" * 72)
    print("ANALYSIS")
    print(response.strip())
    print(BORDER)


def main() -> None:
    """Collect user input and print the AI-generated analysis."""
    idea = input("Enter your business idea: ").strip()
    if not idea:
        print("Please enter a non-empty business idea.")
        return

    try:
        response = analyze_idea(idea)
    except RuntimeError as exc:
        print(f"\nError: {exc}")
        return

    print_report(idea, response)


if __name__ == "__main__":
    main()
