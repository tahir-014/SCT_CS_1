#!/usr/bin/env python3
"""caesar_cipher.py - Improved backend for Caesar Cipher

Features:
- Encrypt/Decrypt letters (preserve case) by default.
- Optional shifting of digits (0-9) when use_digits=True.
- Reusable functions for CLI and GUI.
"""
import string

ALPHA_LOWER = string.ascii_lowercase
ALPHA_UPPER = string.ascii_uppercase
DIGITS = "0123456789"

def shift_char(ch: str, shift: int, use_digits: bool = False) -> str:
    if ch.islower():
        idx = ALPHA_LOWER.index(ch)
        return ALPHA_LOWER[(idx + shift) % 26]
    if ch.isupper():
        idx = ALPHA_UPPER.index(ch)
        return ALPHA_UPPER[(idx + shift) % 26]
    if use_digits and ch.isdigit():
        idx = DIGITS.index(ch)
        return DIGITS[(idx + shift) % 10]
    return ch

def caesar(text: str, shift: int, mode: str = "encrypt", use_digits: bool = False) -> str:
    """Apply Caesar cipher. mode is 'encrypt' or 'decrypt'."""
    if mode not in {"encrypt", "decrypt"}:
        raise ValueError("mode must be 'encrypt' or 'decrypt'")
    if mode == "decrypt":
        shift = -shift
    # Normalize large shifts
    shift = int(shift)
    out = []
    for ch in text:
        out.append(shift_char(ch, shift, use_digits=use_digits))
    return "".join(out)

def demo():
    print("Demo: ")
    print(caesar("Hello World! 123", 3, "encrypt", use_digits=True))
    print(caesar("Khoor Zruog! 456", 3, "decrypt", use_digits=True))

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(description='Improved Caesar cipher (letters and optional digits).')
    p.add_argument('-m','--message', type=str, help='Message to process', required=True)
    p.add_argument('-s','--shift', type=int, help='Shift value (integer)', required=True)
    p.add_argument('-a','--action', choices=['encrypt','decrypt'], default='encrypt')
    p.add_argument('--digits', action='store_true', help='Also shift digits 0-9')
    args = p.parse_args()
    print(caesar(args.message, args.shift, args.action, use_digits=args.digits))
