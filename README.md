# SCT_CS_1_UI — Caesar Cipher (Task 01) — CLI AND UI Version

This repository contains an Caesar Cipher program with both a CLI backend and a simple Tkinter desktop UI for SkillCraft Technology internship Task 1.

## Contents
- `caesar_cipher.py` — Improved backend with letter + optional digit shifting; CLI usage.
- `caesar_cipher_ui.py` — Single-file Tkinter app with Copy & Save buttons.
- `README.md` — This file.

## How to run (CLI)
```bash
python caesar_cipher.py -m "Hello World" -s 3 -a encrypt
# Output: Khoor Zruog

python caesar_cipher.py -m "Khoor Zruog" -s 3 -a decrypt
# Output: Hello World
```

## How to run (GUI)
```bash
python caesar_cipher_ui.py
```


## 🧠 How it Works
For each alphabetic character, we shift its position by `shift` places (mod 26).  
Decryption is simply encryption with a **negative shift**.

Formula for letters (0-indexed):
```
Encrypted = (index + shift) mod 26
Decrypted = (index - shift) mod 26

Features:
- Preserves uppercase/lowercase letters
- Optionally shifts digits (0-9)
- Copy result to clipboard & save to text file from UI

