"""Repeating-key XOR Cipher implementation with Hex and Base64 encoding."""

from __future__ import annotations

import base64


def xor_bytes(data: bytes, key: bytes) -> bytes:
    """Apply repeating-key XOR operation on raw bytes."""
    if not key:
        raise ValueError("XOR key must not be empty.")
    key_len = len(key)
    return bytes(b ^ key[i % key_len] for i, b in enumerate(data))


def encrypt(text: str, key: str, output_format: str = "hex") -> str:
    """Encrypt UTF-8 text with repeating-key XOR and encode output as hex or base64."""
    key_bytes = key.encode("utf-8")
    encrypted = xor_bytes(text.encode("utf-8"), key_bytes)

    fmt = output_format.lower()
    if fmt == "hex":
        return encrypted.hex()
    if fmt == "base64":
        return base64.b64encode(encrypted).decode("ascii")
    raise ValueError("Unsupported output format. Use 'hex' or 'base64'.")


def decrypt(ciphertext: str, key: str, input_format: str = "hex") -> str:
    """Decode hex/base64 ciphertext and decrypt using repeating-key XOR."""
    key_bytes = key.encode("utf-8")
    fmt = input_format.lower()

    try:
        if fmt == "hex":
            raw = bytes.fromhex(ciphertext.strip())
        elif fmt == "base64":
            raw = base64.b64decode(ciphertext.strip(), validate=True)
        else:
            raise ValueError("Unsupported input format. Use 'hex' or 'base64'.")
    except ValueError as exc:
        raise ValueError(f"Invalid {fmt} ciphertext: {exc}") from exc

    decrypted = xor_bytes(raw, key_bytes)
    try:
        return decrypted.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(
            "Decrypted bytes are not valid UTF-8. Check that the key and input format are correct."
        ) from exc
