
from transformers import pipeline

classifier = pipeline("sentiment-analysis")

def analyze_document(text):

    result = classifier(text[:512])[0]

    compliance = "Compliant" if result["label"] == "POSITIVE" else "Review Required"

    return {
        "sentiment": result,
        "compliance_status": compliance
    }
