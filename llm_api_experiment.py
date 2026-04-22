"""
LLM API Experiment - Interacting with Claude via the Anthropic API
Assignment: Use code to interact with an LLM API, experiment with inputs, and inspect outputs.
"""

import anthropic
import json

# Initialize the Anthropic client
# Make sure your ANTHROPIC_API_KEY environment variable is set before running
client = anthropic.Anthropic()

MODEL = "claude-sonnet-4-20250514"  # Claude Sonnet 4 model


# ─────────────────────────────────────────────
# Helper: pretty-print a response
# ─────────────────────────────────────────────
def print_response(label: str, message) -> None:
    print(f"\n{'=' * 60}")
    print(f"EXPERIMENT: {label}")
    print(f"{'=' * 60}")
    print(f"Stop Reason  : {message.stop_reason}")
    print(f"Input Tokens : {message.usage.input_tokens}")
    print(f"Output Tokens: {message.usage.output_tokens}")
    print(f"\n--- Response Text ---\n{message.content[0].text}")


# ─────────────────────────────────────────────
# Experiment 1: Simple factual question
# ─────────────────────────────────────────────
def experiment_1_simple_question():
    """Basic single-turn factual query to observe default behavior."""
    message = client.messages.create(
        model=MODEL,
        max_tokens=512,
        messages=[
            {"role": "user", "content": "What is machine learning? Explain in 3 sentences."}
        ],
    )
    print_response("Simple Factual Question", message)
    return message


# ─────────────────────────────────────────────
# Experiment 2: System prompt + creative task
# ─────────────────────────────────────────────
def experiment_2_system_prompt():
    """Use a system prompt to shape the model's persona and task."""
    message = client.messages.create(
        model=MODEL,
        max_tokens=512,
        system="You are a friendly professor teaching introductory computer science. "
               "Always use a simple analogy when explaining technical concepts.",
        messages=[
            {"role": "user", "content": "Explain what an API is."}
        ],
    )
    print_response("System Prompt – Professor Persona", message)
    return message


# ─────────────────────────────────────────────
# Experiment 3: Temperature effect (creative writing)
# ─────────────────────────────────────────────
def experiment_3_temperature():
    """
    Compare two temperature settings on the same prompt.
    Note: Anthropic's Python SDK exposes temperature via the 'temperature' param (0.0–1.0).
    """
    prompt = "Write a one-sentence tagline for an AI startup."

    low_temp = client.messages.create(
        model=MODEL,
        max_tokens=128,
        temperature=0.0,       # More deterministic
        messages=[{"role": "user", "content": prompt}],
    )

    high_temp = client.messages.create(
        model=MODEL,
        max_tokens=128,
        temperature=1.0,       # More creative / varied
        messages=[{"role": "user", "content": prompt}],
    )

    print_response("Temperature 0.0 (Deterministic)", low_temp)
    print_response("Temperature 1.0 (Creative)",      high_temp)
    return low_temp, high_temp


# ─────────────────────────────────────────────
# Experiment 4: Multi-turn conversation
# ─────────────────────────────────────────────
def experiment_4_multi_turn():
    """Simulate a short back-and-forth conversation."""
    conversation = [
        {"role": "user",      "content": "Hi! I want to learn about neural networks."},
        {"role": "assistant", "content": "Great! Neural networks are computing systems loosely "
                                          "inspired by biological neural networks in brains. "
                                          "What aspect would you like to start with?"},
        {"role": "user",      "content": "How does a neuron work in a neural network?"},
    ]

    message = client.messages.create(
        model=MODEL,
        max_tokens=512,
        messages=conversation,
    )
    print_response("Multi-Turn Conversation", message)
    return message


# ─────────────────────────────────────────────
# Experiment 5: Structured JSON output
# ─────────────────────────────────────────────
def experiment_5_structured_output():
    """Ask the model to return structured JSON and parse it in Python."""
    message = client.messages.create(
        model=MODEL,
        max_tokens=512,
        system="You are a data assistant. Always respond with valid JSON only—no extra text.",
        messages=[
            {
                "role": "user",
                "content": (
                    "Give me 3 programming languages with their primary use case. "
                    "Return a JSON array where each element has 'language' and 'use_case' keys."
                ),
            }
        ],
    )

    raw_text = message.content[0].text
    print_response("Structured JSON Output", message)

    # Parse and pretty-print the JSON
    try:
        parsed = json.loads(raw_text)
        print("\n--- Parsed Python Object ---")
        for item in parsed:
            print(f"  {item['language']}: {item['use_case']}")
    except json.JSONDecodeError as e:
        print(f"\n[Warning] Could not parse JSON: {e}")

    return message


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("Running LLM API Experiments with Anthropic Claude\n")

    experiment_1_simple_question()
    experiment_2_system_prompt()
    experiment_3_temperature()
    experiment_4_multi_turn()
    experiment_5_structured_output()

    print(f"\n{'=' * 60}")
    print("All experiments complete!")
    print(f"{'=' * 60}")
