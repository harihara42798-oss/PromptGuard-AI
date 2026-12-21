# PromptGuard AI

A defensive AI input-screening prototype using explainable pattern rules, risk scoring, limited redaction and a local FastAPI dashboard.

## Run locally

Requires Python 3.10+.

```sh
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 in a browser. API documentation is at /docs. Use synthetic inputs only.

## Policy
Scores 0–24 allow, 25–69 review, 70–100 block. These are illustrative policy decisions returned by the API, not enforcement on a real agent. The dashboard does not connect to an LLM or execute input. The preview masks email addresses and simple credential assignments, but is not a complete data-loss prevention system.

## Tests
```sh
python -m unittest -v
```

## Limitations
Rules can miss paraphrases, other languages, encoded content and indirect attacks, and can flag legitimate discussion. Scores are not calibrated probabilities. No trained ML model is included. Do not expose the unauthenticated demo publicly. Production agents need separate authorization, least-privilege tools, trusted instruction boundaries, output checks and human approval for sensitive actions. This prototype does not guarantee security.
