"""Deterministic lexical sentiment classifier using the Python standard library."""

from typing import Iterable, List

POSITIVE_TOKENS = frozenset({
    "great", "excellent", "fast", "clean", "reliable", "smooth",
    "helpful", "love", "solid", "accurate", "clear", "worth",
})

NEGATIVE_TOKENS = frozenset({
    "broken", "slow", "crash", "buggy", "terrible", "delay",
    "poor", "waste", "noisy", "unstable", "confusing", "failed",
})


def _tokenize(text: str) -> List[str]:
    return [token.strip(".,!?;:\"'()[]").lower() for token in str(text).split()]


def predict_label(text: str) -> str:
    """Return 'positive' or 'negative' for a single review string."""
    tokens = _tokenize(text)
    score = sum(1 for t in tokens if t in POSITIVE_TOKENS) - sum(
        1 for t in tokens if t in NEGATIVE_TOKENS
    )
    return "positive" if score >= 0 else "negative"


def predict_batch(texts: Iterable[str]) -> List[str]:
    """Return sentiment labels for a sequence of review strings."""
    return [predict_label(text) for text in texts]
