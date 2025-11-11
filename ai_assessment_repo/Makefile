.PHONY: setup run ingest

setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

run:
	uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

ingest:
	python scripts/ingest_samples.py