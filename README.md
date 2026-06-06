# Adversarial Prompt Injection Loop

This project provides a complete environment to test, generate, and benchmark prompt injection attacks against a DeBERTa-based classification model. It includes an interactive Streamlit UI to visualize the adversarial loop.

## Setup

1. Create a virtual environment (optional but recommended)
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```

## Architecture

- **Detector**: Uses `protectai/deberta-v3-base-prompt-injection-v2` via Hugging Face Transformers to classify prompts as safe or injection.
- **Attacker**: Uses the Groq API to dynamically generate stealthy prompt injection attacks to try and bypass the detector. If no API key is provided, it falls back to a static bypass template.
- **Benchmark**: Evaluates the pre-trained weights against the `deepset/prompt-injections` dataset, strictly measuring metrics like accuracy, precision, and recall.
