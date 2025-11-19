# LLM Prompt Comparison Tool

A Python tool that tests one question against multiple prompt templates and compares responses with metrics.

## What It Does

- Takes a single question as input
- Runs it through 3 different prompt engineering templates:
  - Direct (simple, no framing)
  - Structured (clear instructions and format)
  - Chain of Thought (step-by-step reasoning)
- Returns side-by-side comparisons with metrics:
  - Response time
  - Token usage (input/output)
  - Word count
  - Character count

## Skills Demonstrated

- Prompt engineering
- LLM evaluation and testing
- Python scripting
- API integration (Anthropic Claude)
- Systematic A/B testing methodology

## Setup

1. Clone this repo
2. Install dependencies: `pip3 install -r requirements.txt`
3. Create a `.env` file with your Anthropic API key:
```
   ANTHROPIC_API_KEY=your_key_here
```

## Usage
```bash
python3 compare_prompts.py "Your question here"
```

Example:
```bash
python3 compare_prompts.py "What are the key considerations when implementing a RAG pipeline?"
```

## Requirements

- Python 3.12+
- Anthropic API key