# LLM API Experiment

**Assignment:** Use code to interact with an LLM API, experiment with a couple of inputs, and inspect outputs.  
**Duration:** 4/15/2026 – 4/22/2026

---

## Overview

This project demonstrates how to interact with the **Anthropic Claude API** programmatically using Python — instead of the web UI. It covers five distinct experiments that explore different API features and parameters.

---

## Experiments

| # | Name | What It Tests |
|---|------|---------------|
| 1 | Simple Factual Question | Basic single-turn request; inspects `stop_reason` and token usage |
| 2 | System Prompt | Shapes the model's persona and response style |
| 3 | Temperature | Compares deterministic (`0.0`) vs. creative (`1.0`) outputs |
| 4 | Multi-Turn Conversation | Simulates a back-and-forth dialogue using conversation history |
| 5 | Structured JSON Output | Forces structured output and parses it in Python |

---

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/llm-api-experiment.git
cd llm-api-experiment
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your API key
Get your key from [console.anthropic.com](https://console.anthropic.com).

**macOS/Linux:**
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="your-api-key-here"
```

### 4. Run the experiments
```bash
python llm_api_experiment.py
```

---

## Sample Output

```
============================================================
EXPERIMENT: Simple Factual Question
============================================================
Stop Reason  : end_turn
Input Tokens : 20
Output Tokens: 87

--- Response Text ---
Machine learning is a branch of artificial intelligence ...
```

---

## Key Concepts Demonstrated

- **`client.messages.create()`** — the core API call
- **`model`** — specifying which Claude model to use
- **`max_tokens`** — controlling output length
- **`temperature`** — tuning creativity vs. determinism
- **`system`** — setting a persistent persona or instruction
- **`messages`** — passing single-turn or multi-turn conversation history
- **`usage`** — inspecting input/output token counts
- **`stop_reason`** — understanding why the model stopped generating

---

## Files

```
.
├── llm_api_experiment.py   # Main experiment script
├── requirements.txt        # Python dependencies
└── README.md               # This file
```
