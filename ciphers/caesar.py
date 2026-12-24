"""Caesar Cipher implementation with automatic brute-force cracking."""

from __future__ import annotations

import re
from typing import Dict, List

# Standard English letter frequency (%)
ENGLISH_FREQ: Dict[str, float] = {
    "a": 8.167, "b": 1.492, "c": 2.782, "d": 4.253, "e": 12.702,
    "f": 2.228, "g": 2.015, "h": 6.094, "i": 6.966, "j": 0.153,
    "k": 0.772, "l": 4.025, "m": 2.406, "n": 6.749, "o": 7.507,
    "p": 1.929, "q": 0.095, "r": 5.987, "s": 6.327, "t": 9.056,
    "u": 2.758, "v": 0.978, "w": 2.360, "x": 0.150, "y": 1.974,
    "z": 0.074,
}

# Common short words used to boost ranking accuracy on short ciphertexts
COMMON_WORDS = {
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "i",
    "it", "for", "not", "on", "with", "he", "as", "you", "do", "at",
    "this", "but", "his", "by", "from", "they", "we", "say", "her", "she",
    "or", "an", "will", "my", "one", "all", "would", "there", "their", "is",
    "are", "was", "were", "can", "hello", "world", "secret", "message",
    "attack", "dawn", "cipher", "code", "key", "text", "test", "meet",
    "xin", "chao", "viet", "nam", "mat", "ma", "khoa", "tin", "nhan",
}


def encrypt(text: str, shift: int) -> str:
    """Encrypt text using Caesar cipher with the given integer shift."""
    shift = shift % 26
    result: List[str] = []
    for ch in text:
        if "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        elif "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(ch)
    return "".join(result)


def decrypt(text: str, shift: int) -> str:
    """Decrypt Caesar-encrypted text with the given integer shift."""
    return encrypt(text, -shift)


def score_plaintext(text: str) -> float:
    """Score candidate plaintext (higher is better) using chi-squared frequency and word hits."""
    letters = [ch.lower() for ch in text if "a" <= ch.lower() <= "z"]
    total = len(letters)
    if total == 0:
        return 0.0

    counts: Dict[str, int] = {}
    for ch in letters:
        counts[ch] = counts.get(ch, 0) + 1

    chi_squared = 0.0
    for letter, expected_pct in ENGLISH_FREQ.items():
        observed = counts.get(letter, 0)
        expected = total * (expected_pct / 100.0)
        chi_squared += ((observed - expected) ** 2) / expected

    # Convert chi-squared (lower is better) into a 0..100 frequency score
    freq_score = 100.0 / (1.0 + (chi_squared / max(total, 1)) * 0.25)

    # Bonus for recognizable words (helps significantly on short inputs)
    words = re.findall(r"[a-zA-Z]+", text.lower())
    word_hits = sum(1 for w in words if w in COMMON_WORDS)
    word_ratio = word_hits / max(len(words), 1)
    word_bonus = word_ratio * 40.0

    return round(freq_score + word_bonus, 2)


def brute_force(ciphertext: str, include_zero: bool = False) -> List[Dict[str, object]]:
    """Try all Caesar shifts and return candidates ranked from most likely to least likely."""
    start = 0 if include_zero else 1
    candidates: List[Dict[str, object]] = []
    for shift in range(start, 26):
        candidate = decrypt(ciphertext, shift)
        candidates.append(
            {
                "shift": shift,
                "plaintext": candidate,
                "score": score_plaintext(candidate),
            }
        )
    candidates.sort(key=lambda item: float(item["score"]), reverse=True)
    return candidates


def auto_crack(ciphertext: str) -> Dict[str, object]:
    """Automatically find the highest-scoring Caesar decryption candidate."""
    candidates = brute_force(ciphertext, include_zero=False)
    return candidates[0]
