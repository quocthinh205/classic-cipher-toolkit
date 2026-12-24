#!/usr/bin/env python3
"""Classic Cipher Toolkit - CLI & Interactive Mode."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Optional

from ciphers import atbash, caesar, rail_fence, vigenere, xor_cipher


def _read_text(text: Optional[str], input_file: Optional[str]) -> str:
    if text is not None:
        return text
    if input_file is not None:
        return Path(input_file).read_text(encoding="utf-8")
    raise ValueError("Please provide either -t/--text or -i/--input-file.")


def _write_output(result: str, output_file: Optional[str]) -> None:
    if output_file:
        Path(output_file).write_text(result, encoding="utf-8")
        print(f"Saved output to: {output_file}")
    else:
        print(result)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="classic-cipher-toolkit",
        description=(
            "Classic Cipher Toolkit - Encrypt, decrypt, and crack classical ciphers "
            "(Caesar, Vigenere, Atbash, XOR, Rail Fence)."
        ),
    )
    subparsers = parser.add_subparsers(dest="algorithm", help="Cipher algorithm")

    # Caesar
    p_caesar = subparsers.add_parser("caesar", help="Caesar cipher & automatic brute-force")
    p_caesar.add_argument(
        "mode",
        choices=["encrypt", "decrypt", "bruteforce"],
        help="Operation mode",
    )
    p_caesar.add_argument("-t", "--text", help="Input text")
    p_caesar.add_argument("-i", "--input-file", help="Read input text from file")
    p_caesar.add_argument("-o", "--output-file", help="Write result to file")
    p_caesar.add_argument("-s", "--shift", type=int, help="Shift value (required for encrypt/decrypt)")
    p_caesar.add_argument(
        "--top",
        type=int,
        default=5,
        help="Number of top ranked results to show for bruteforce (default: 5, use 25 for all)",
    )

    # Vigenere
    p_vig = subparsers.add_parser("vigenere", help="Vigenere cipher")
    p_vig.add_argument("mode", choices=["encrypt", "decrypt"], help="Operation mode")
    p_vig.add_argument("-t", "--text", help="Input text")
    p_vig.add_argument("-i", "--input-file", help="Read input text from file")
    p_vig.add_argument("-o", "--output-file", help="Write result to file")
    p_vig.add_argument("-k", "--key", required=True, help="Alphabetic encryption key")

    # Atbash
    p_atbash = subparsers.add_parser("atbash", help="Atbash cipher (symmetric)")
    p_atbash.add_argument("-t", "--text", help="Input text")
    p_atbash.add_argument("-i", "--input-file", help="Read input text from file")
    p_atbash.add_argument("-o", "--output-file", help="Write result to file")

    # XOR
    p_xor = subparsers.add_parser("xor", help="Repeating-key XOR cipher")
    p_xor.add_argument("mode", choices=["encrypt", "decrypt"], help="Operation mode")
    p_xor.add_argument("-t", "--text", help="Input text (plaintext or encoded ciphertext)")
    p_xor.add_argument("-i", "--input-file", help="Read input from file")
    p_xor.add_argument("-o", "--output-file", help="Write result to file")
    p_xor.add_argument("-k", "--key", required=True, help="Secret key string")
    p_xor.add_argument(
        "-f",
        "--format",
        choices=["hex", "base64"],
        default="hex",
        help="Ciphertext encoding format (default: hex)",
    )

    # Rail Fence
    p_rail = subparsers.add_parser("railfence", help="Rail Fence (zig-zag) cipher")
    p_rail.add_argument("mode", choices=["encrypt", "decrypt"], help="Operation mode")
    p_rail.add_argument("-t", "--text", help="Input text")
    p_rail.add_argument("-i", "--input-file", help="Read input text from file")
    p_rail.add_argument("-o", "--output-file", help="Write result to file")
    p_rail.add_argument("-r", "--rails", type=int, required=True, help="Number of rails (>= 2)")

    return parser


def run_cli(args: argparse.Namespace) -> int:
    text = _read_text(args.text, args.input_file)

    if args.algorithm == "caesar":
        if args.mode == "bruteforce":
            results = caesar.brute_force(text)
            best = results[0]
            lines = [
                f"[Best Match / Ket qua kha thi nhat] Shift={best['shift']} (Score: {best['score']}): {best['plaintext']}",
                "-" * 72,
            ]
            limit = max(1, min(args.top, len(results)))
            for idx, item in enumerate(results[:limit], start=1):
                lines.append(
                    f"#{idx:<2} | Shift {item['shift']:>2} | Score {item['score']:>6.2f} | {item['plaintext']}"
                )
            _write_output("\n".join(lines), args.output_file)
            return 0

        if args.shift is None:
            raise ValueError("Shift (-s/--shift) is required for Caesar encrypt/decrypt.")
        output = caesar.encrypt(text, args.shift) if args.mode == "encrypt" else caesar.decrypt(text, args.shift)
        _write_output(output, args.output_file)
        return 0

    if args.algorithm == "vigenere":
        output = vigenere.encrypt(text, args.key) if args.mode == "encrypt" else vigenere.decrypt(text, args.key)
        _write_output(output, args.output_file)
        return 0

    if args.algorithm == "atbash":
        _write_output(atbash.transform(text), args.output_file)
        return 0

    if args.algorithm == "xor":
        output = (
            xor_cipher.encrypt(text, args.key, output_format=args.format)
            if args.mode == "encrypt"
            else xor_cipher.decrypt(text, args.key, input_format=args.format)
        )
        _write_output(output, args.output_file)
        return 0

    if args.algorithm == "railfence":
        output = (
            rail_fence.encrypt(text, args.rails)
            if args.mode == "encrypt"
            else rail_fence.decrypt(text, args.rails)
        )
        _write_output(output, args.output_file)
        return 0

    return 1


def interactive_menu() -> None:
    """Launch bilingual interactive terminal menu."""
    banner = """
============================================================
   CLASSIC CIPHER TOOLKIT | CONG CU MA HOA CO DIEN
============================================================
  1. Caesar Cipher (Encrypt / Decrypt)
  2. Caesar Auto Brute-Force (Tu dong pha ma Caesar)
  3. Vigenere Cipher (Encrypt / Decrypt)
  4. Atbash Cipher (Encrypt / Decrypt)
  5. XOR Cipher (Encrypt / Decrypt - Hex / Base64)
  6. Rail Fence Cipher (Encrypt / Decrypt)
  0. Exit / Thoat
============================================================
"""
    while True:
        print(banner)
        choice = input("Choose / Chon [0-6]: ").strip()

        if choice == "0":
            print("Goodbye! / Tam biet!")
            break

        try:
            if choice == "1":
                mode = input("Mode [e=Encrypt / d=Decrypt]: ").strip().lower()
                text = input("Text / Van ban: ")
                shift = int(input("Shift / Do dich (so nguyen): ").strip())
                res = caesar.encrypt(text, shift) if mode.startswith("e") else caesar.decrypt(text, shift)
                print(f"\n=> Result / Ket qua: {res}\n")

            elif choice == "2":
                ciphertext = input("Caesar Ciphertext / Ban ma: ")
                results = caesar.brute_force(ciphertext)
                best = results[0]
                print(f"\n[BEST MATCH] Shift = {best['shift']} (Score: {best['score']})")
                print(f"=> {best['plaintext']}\n")
                show_all = input("Show all 25 shifts? / Hien thi tat ca 25 shift? [y/N]: ").strip().lower()
                limit = 25 if show_all == "y" else 5
                for idx, item in enumerate(results[:limit], start=1):
                    print(f"  #{idx:<2} | Shift {item['shift']:>2} | Score {item['score']:>6.2f} | {item['plaintext']}")
                print()

            elif choice == "3":
                mode = input("Mode [e=Encrypt / d=Decrypt]: ").strip().lower()
                text = input("Text / Van ban: ")
                key = input("Key / Khoa chu (A-Z): ")
                res = vigenere.encrypt(text, key) if mode.startswith("e") else vigenere.decrypt(text, key)
                print(f"\n=> Result / Ket qua: {res}\n")

            elif choice == "4":
                text = input("Text / Van ban: ")
                print(f"\n=> Result / Ket qua: {atbash.transform(text)}\n")

            elif choice == "5":
                mode = input("Mode [e=Encrypt / d=Decrypt]: ").strip().lower()
                fmt = input("Format [hex / base64] (default: hex): ").strip().lower() or "hex"
                text = input("Text / Van ban: ")
                key = input("Secret Key / Khoa bi mat: ")
                res = (
                    xor_cipher.encrypt(text, key, output_format=fmt)
                    if mode.startswith("e")
                    else xor_cipher.decrypt(text, key, input_format=fmt)
                )
                print(f"\n=> Result / Ket qua: {res}\n")

            elif choice == "6":
                mode = input("Mode [e=Encrypt / d=Decrypt]: ").strip().lower()
                text = input("Text / Van ban: ")
                rails = int(input("Rails / So hang (>= 2): ").strip())
                res = rail_fence.encrypt(text, rails) if mode.startswith("e") else rail_fence.decrypt(text, rails)
                print(f"\n=> Result / Ket qua: {res}\n")

            else:
                print("Invalid choice. Please enter a number from 0 to 6.")
        except Exception as exc:
            print(f"\n[Error / Loi]: {exc}\n")


def main() -> int:
    if len(sys.argv) == 1:
        interactive_menu()
        return 0

    parser = build_parser()
    args = parser.parse_args()
    if not args.algorithm:
        parser.print_help()
        return 1

    try:
        return run_cli(args)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
