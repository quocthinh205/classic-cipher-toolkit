"""Atbash Cipher implementation (symmetric alphabet reversal)."""

from __future__ import annotations

from typing import List


def transform(text: str) -> str:
    """Apply Atbash substitution (A <-> Z, a <-> z) to ASCII letters."""
    result: List[str] = []
    for ch in text:
        if "A" <= ch <= "Z":
            result.append(chr(ord("Z") - (ord(ch) - ord("A"))))
        elif "a" <= ch <= "z":
            result.append(chr(ord("z") - (ord(ch) - ord("a"))))
        else:
            result.append(ch)
    return "".join(result)


def encrypt(text: str) -> str:
    """Encrypt text with Atbash cipher."""
    return transform(text)


def decrypt(text: str) -> str:
    """Decrypt text with Atbash cipher (identical to encrypt)."""
    return transform(text)
