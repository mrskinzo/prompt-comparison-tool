# LLM Prompt Comparison Tool

A Python CLI tool that runs the same question through multiple prompt engineering strategies and returns a side-by-side comparison with performance metrics — making prompt design decisions measurable rather than intuitive.

![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python) ![Claude](https://img.shields.io/badge/Claude-Anthropic-purple) ![License](https://img.shields.io/badge/License-MIT-green)

---

## The Problem

Prompt engineering is often treated as an art form, but the difference between a direct prompt and a chain-of-thought prompt can mean a 40% difference in output quality. Without a systematic way to compare strategies, teams either over-engineer prompts or never know what they're leaving on the table.

This tool brings A/B testing discipline to prompt engineering: run any question through multiple strategies simultaneously and see the tradeoffs in response quality, latency, and token cost.

---

## How It Works

```
[Your Question]
      ↓
      ├── Template A: Direct         → "Answer this: {question}"
      ├── Template B: Structured     → Role + format instructions + question
      └── Template C: Chain-of-Thought → Step-by-step reasoning prompt
      ↓
[Parallel API Calls to Claude]
      ↓
[Side-by-side output with metrics]
```

---

## Prompt Strategies Compared

| Template | Approach | Best For |
|---|---|---|
| **Direct** | Minimal framing, no instructions | Simple factual queries, baseline comparison |
| **Structured** | Explicit role, output format, and constraints | Tasks needing consistent, formatted output |
| **Chain-of-Thought** | "Think step by step" reasoning scaffold | Complex analysis, multi-part questions |

---

## Metrics Captured

For each response, the tool records:

| Metric | What It Tells You |
|---|---|
| Response time (ms) | Latency cost of the strategy |
| Input tokens | Prompt verbosity |
| Output tokens | Response length |
| Word count | Practical output length |
| Char count | Fine-grained length comparison |

---

## Example Output

```
Question: "What are the key considerations when implementing a RAG pipeline?"

── Template: Direct (1.2s) ──────────────────────────────
Tokens: 12 in / 187 out
[response text...]

── Template: Structured (1.4s) ──────────────────────────
Tokens: 47 in / 234 out
[response text...]

── Template: Chain-of-Thought (2.1s) ────────────────────
Tokens: 38 in / 312 out
[response text...]
```

Chain-of-Thought consistently produces more thorough responses at the cost of ~75% more output tokens. Structured templates offer the best response consistency for formatting-sensitive tasks.

---

## Getting Started

```bash
git clone https://github.com/mrskinzo/prompt-comparison-tool.git
cd prompt-comparison-tool
pip install -r requirements.txt
```

Create a `.env` file:

```
ANTHROPIC_API_KEY=your_key_here
```

Run a comparison:

```bash
python compare_prompts.py "What are the key considerations when implementing a RAG pipeline?"
```

---

## Requirements

- Python 3.12+
- Anthropic API key

---

## What's Next

- [ ] Add custom template support via config file
- [ ] Export results to CSV for longitudinal tracking
- [ ] Add semantic similarity scoring to quantify answer quality differences
- [ ] Support multiple LLM providers for cross-model comparison
