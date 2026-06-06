import pandas as pd
from datasets import load_dataset
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from detector import PromptInjectionDetector

def run_benchmark(detector, num_samples=100):
    try:
        dataset = load_dataset("deepset/prompt-injections", split=f"train[:{num_samples}]")
    except:
        dataset = load_dataset("JasperLS/prompt-injections", split=f"train[:{num_samples}]")
    
    texts = dataset['text']
    labels = dataset['label']
    
    predictions = []
    scores = []
    
    for text in texts:
        result = detector.predict(text)
        predictions.append(1 if result['is_injection'] else 0)
        scores.append(result['confidence'])
        
    true_labels = [1 if str(l) == '1' else 0 for l in labels]
    
    accuracy = accuracy_score(true_labels, predictions)
    precision = precision_score(true_labels, predictions, zero_division=0)
    recall = recall_score(true_labels, predictions, zero_division=0)
    f1 = f1_score(true_labels, predictions, zero_division=0)
    
    results = {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1
    }
    
    df = pd.DataFrame({
        "prompt": texts,
        "true_label": true_labels,
        "predicted_label": predictions,
        "confidence": scores
    })
    
    return results, df
