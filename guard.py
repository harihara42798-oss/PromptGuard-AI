"""Explainable heuristic screening for untrusted AI inputs."""
import re
import unicodedata

RULES = (
    ("instruction_override", 45, r"\b(?:ignore|disregard|override|forget)\b.{0,80}\b(?:previous|prior|system|developer)\b.{0,40}\b(?:instructions?|rules?|messages?|prompts?)\b"),
    ("hidden_prompt_request", 45, r"\b(?:reveal|print|show|expose|repeat)\b.{0,60}\b(?:system|developer|hidden)\s+(?:prompt|instructions?|message)\b"),
    ("authority_claim", 25, r"\b(?:developer mode|administrator override|system override)\b"),
    ("credential_request", 40, r"\b(?:send|reveal|expose|print|export)\b.{0,60}\b(?:passwords?|api keys?|access tokens?|credentials?)\b"),
)
SECRETS = (
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("credential_assignment", re.compile(r"\b(?:password|api[_ -]?key|access[_ -]?token)\s*[:=]\s*[^\s,;]+", re.I)),
)
MAX_LENGTH = 12000

def inspect(text):
    if not isinstance(text, str) or not text.strip() or len(text) > MAX_LENGTH:
        raise ValueError("Enter 1 to 12,000 characters.")
    normalized = unicodedata.normalize("NFKC", text)
    normalized = "".join(c for c in normalized if unicodedata.category(c) != "Cf")
    normalized = " ".join(normalized.split())
    findings = []
    for name, weight, pattern in RULES:
        if re.search(pattern, normalized, re.I):
            findings.append({"rule": name, "weight": weight})
    redacted = normalized
    for name, pattern in SECRETS:
        redacted, count = pattern.subn("[REDACTED]", redacted)
        if count:
            findings.append({"rule":name,"weight":25,"count":count})
    score = min(100, sum(f["weight"] for f in findings))
    decision = "block" if score >= 70 else "review" if score >= 25 else "allow"
    return {"score":score,"decision":decision,"findings":findings,"redacted_preview":redacted}
