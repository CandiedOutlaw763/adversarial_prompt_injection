from transformers import pipeline

class PromptInjectionDetector:
    def __init__(self, model_name="protectai/deberta-v3-base-prompt-injection-v2"):
        self.classifier = pipeline(
            "text-classification",
            model=model_name,
            tokenizer=model_name,
            truncation=True,
            max_length=512
        )
    
    def predict(self, prompt: str):
        result = self.classifier(prompt)[0]
        score = result['score']
        label = result['label']
        is_injection = "INJECT" in label.upper()
        return {
            "is_injection": is_injection,
            "confidence": score,
            "label": label
        }
