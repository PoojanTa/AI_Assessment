from typing import List, Dict
import os
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

# Default local model (small and free). Candidate can swap to a different HF model.
DEFAULT_MODEL = os.getenv('SUMMARIZER_MODEL', 'sshleifer/distilbart-cnn-12-6')

def _get_summarizer():
    # Loading a summarization pipeline. For structured JSON output we use prompting.
    summarizer = pipeline('summarization', model=DEFAULT_MODEL, truncation=True)
    return summarizer

def _extract_patient(text: str) -> Dict:
    # Very simple heuristic extraction as fallback; LLM-based extraction preferred.
    # Here we prepare prompt-based summarization to produce JSON.
    return {"Patient": None, "Diagnosis": None, "Treatment": None, "Follow-up": None}

def summarize_one(text: str):
    summarizer = _get_summarizer()
    # Compose a guided prompt to produce structured JSON
    prompt = (
        "Summarize the following clinical note into a JSON with keys: Patient, Diagnosis, Treatment, Follow-up. "
        "If any field is missing, use null. Provide short concise values.\n\nNote:\n" + text
    )
    out = summarizer(prompt, max_length=256, min_length=30, do_sample=False)[0]['summary_text']
    # The summarizer may not return strict JSON; we wrap it in a best-effort structure.
    # For robust results, use an LLM (OpenAI) with a JSON schema enforcement step.
    return out

def summarize_text_batch(items: List[Dict]):
    results = []
    for it in items:
        text = it.get('text') or ''
        summarized = summarize_one(text)
        results.append({'id': it.get('filename'), 'summary': summarized})
    return results