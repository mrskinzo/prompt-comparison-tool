# Three different prompt templates to compare

def direct_prompt(question):
    """Simple, straightforward prompt"""
    return f"{question}"

def structured_prompt(question):
    """Prompt with clear structure and instructions"""
    return f"""Please answer the following question clearly and concisely.

Question: {question}

Provide a direct answer followed by a brief explanation if needed."""

def chain_of_thought_prompt(question):
    """Prompt that encourages step-by-step reasoning"""
    return f"""Let's approach this step-by-step.

Question: {question}

Please:
1. Break down the question
2. Think through the key considerations
3. Provide your answer with reasoning"""

# Dictionary to make it easy to iterate through templates
TEMPLATES = {
    "Direct": direct_prompt,
    "Structured": structured_prompt,
    "Chain of Thought": chain_of_thought_prompt
}
