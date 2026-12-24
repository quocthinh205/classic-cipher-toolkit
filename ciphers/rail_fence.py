"""Rail Fence (Zig-Zag Transposition) Cipher implementation."""

from __future__ import annotations

from typing import List


def _validate_rails(rails: int) -> None:
    if rails < 2:
        raise ValueError("Number of rails must be an integer >= 2.")


def _rail_pattern(length: int, rails: int) -> List[int]:
    """Return the rail index visited at each character position."""
    pattern: List[int] = []
    rail = 0
    direction = 1
    for _ in range(length):
        pattern.append(rail)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction
    return pattern


def encrypt(text: str, rails: int) -> str:
    """Encrypt text using Rail Fence transposition with the given number of rails."""
    _validate_rails(rails)
    if len(text) <= 1 or rails >= len(text):
        return text

    fence: List[List[str]] = [[] for _ in range(rails)]
    for ch, rail in zip(text, _rail_pattern(len(text), rails)):
        fence[rail].append(ch)
    return "".join("".join(row) for row in fence)


def decrypt(ciphertext: str, rails: int) -> str:
    """Decrypt Rail Fence ciphertext with the given number of rails."""
    _validate_rails(rails)
    length = len(ciphertext)
    if length <= 1 or rails >= length:
        return ciphertext

    pattern = _rail_pattern(length, rails)

    # Count how many characters belong to each rail
    rail_counts = [0] * rails
    for rail in pattern:
        rail_counts[rail] += 1

    # Slice ciphertext into each rail
    rail_slices: List[List[str]] = []
    cursor = 0
    for count in rail_counts:
        rail_slices.append(list(ciphertext[cursor : cursor + count]))
        cursor += count

    # Reconstruct original text following the zig-zag pattern
    rail_positions = [0] * rails
    result: List[str] = []
    for rail in pattern:
        pos = rail_positions[rail]
        result.append(rail_slices[rail][pos])
        rail_positions[rail] += 1

    return "".join(result)
