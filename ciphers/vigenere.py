"""Vigenere Cipher implementation."""

from __future__ import annotations

from typing import List


def _extract_key_shifts(key: str) -> List[int]:
    """Extract alphabetic shift values (0..25) from the key string."""
    shifts = [ord(ch.upper()) - ord("A") for ch in key if ch.isascii() and ch.isalpha()]
    if not shifts:
        raise ValueError("Vigenere key must contain at least one ASCII letter (A-Z).")
    return shifts


def encrypt(text: str, key: str) -> str:
    """Encrypt text using the Vigenere cipher."""
    shifts = _extract_key_shifts(key)
    result: List[str] = []
    key_idx = 0

    for ch in text:
        if "A" <= ch <= "Z":
            shift = shifts[key_idx % len(shifts)]
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
            key_idx += 1
        elif "a" <= ch <= "z":
            shift = shifts[key_idx % len(shifts)]
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
            key_idx += 1
        else:
            result.append(ch)
    return "".join(result)


def decrypt(text: str, key: str) -> str:
    """Decrypt Vigenere-encrypted text using the provided key."""
    shifts = _extract_key_shifts(key)
    result: List[str] = []
    key_idx = 0

    for ch in text:
        if "A" <= ch <= "Z":
            shift = shifts[key_idx % len(shifts)]
            result.append(chr((ord(ch) - ord("A") - shift) % 26 + ord("A")))
            key_idx += 1
        elif "a" <= ch <= "z":
            shift = shifts[key_idx % len(shifts)]
            result.append(chr((ord(ch) - ord("a") - shift) % 26 + ord("a")))
            key_idx += 1
        else:
            result.append(ch)
    return "".join(result)
