#!/usr/bin/env python3
"""caesar_cipher_ui.py - Tkinter UI for Caesar Cipher

Features:
- Enter text, enter shift, choose Encrypt/Decrypt
- Option: shift digits (0-9)
- Buttons: Run, Copy Result, Save Result, Clear
- Uses functions from backend (embedded for single-file ease)
"""
import tkinter as tk
from tkinter import messagebox, filedialog

# --- Backend functions (copied here for a single-file app) ---
ALPHA_LOWER = "abcdefghijklmnopqrstuvwxyz"
ALPHA_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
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
    if mode not in {"encrypt", "decrypt"}:
        raise ValueError("mode must be 'encrypt' or 'decrypt'")
    if mode == "decrypt":
        shift = -shift
    shift = int(shift)
    return "".join(shift_char(ch, shift, use_digits) for ch in text)

# --- UI ---
def run_cipher():
    msg = txt_input.get("1.0", "end").rstrip("\n")
    if not msg:
        messagebox.showwarning("Input required", "Please enter a message to process.")
        return
    try:
        sh = int(entry_shift.get())
    except ValueError:
        messagebox.showerror("Invalid Shift", "Shift must be an integer (e.g., 3).")
        return
    mode = mode_var.get()
    use_digits = digits_var.get()
    try:
        res = caesar(msg, sh, mode, use_digits)
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return
    txt_result.config(state="normal")
    txt_result.delete("1.0", "end")
    txt_result.insert("1.0", res)
    txt_result.config(state="disabled")

def copy_result():
    txt = txt_result.get("1.0", "end").rstrip("\n")
    if not txt:
        return
    root.clipboard_clear()
    root.clipboard_append(txt)
    messagebox.showinfo("Copied", "Result copied to clipboard.")

def save_result():
    txt = txt_result.get("1.0", "end").rstrip("\n")
    if not txt:
        messagebox.showwarning("No result", "No result to save. Run the cipher first.")
        return
    path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files","*.txt"), ("All files","*.*")])
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
        messagebox.showinfo("Saved", f"Result saved to {path}")

def clear_all():
    txt_input.delete("1.0", "end")
    entry_shift.delete(0, "end")
    txt_result.config(state="normal")
    txt_result.delete("1.0", "end")
    txt_result.config(state="disabled")

root = tk.Tk()
root.title("Caesar Cipher — SkillCraft Task 1 (UI)")
root.geometry("640x520")
root.resizable(False, False)
root.config(padx=12, pady=12)

# Input
lbl = tk.Label(root, text="Enter message:")
lbl.pack(anchor="w")
txt_input = tk.Text(root, height=6, width=76)
txt_input.pack(pady=(0,8))

frame_controls = tk.Frame(root)
frame_controls.pack(fill="x", pady=(0,8))

tk.Label(frame_controls, text="Shift:").pack(side="left")
entry_shift = tk.Entry(frame_controls, width=6)
entry_shift.pack(side="left", padx=(4,12))

mode_var = tk.StringVar(value="encrypt")
tk.Radiobutton(frame_controls, text="Encrypt", variable=mode_var, value="encrypt").pack(side="left")
tk.Radiobutton(frame_controls, text="Decrypt", variable=mode_var, value="decrypt").pack(side="left", padx=(0,12))

digits_var = tk.BooleanVar(value=False)
tk.Checkbutton(frame_controls, text="Also shift digits (0-9)", variable=digits_var).pack(side="left")

btn_run = tk.Button(frame_controls, text="Run Cipher", command=run_cipher)
btn_run.pack(side="right")

# Result
tk.Label(root, text="Result:").pack(anchor="w", pady=(8,0))
txt_result = tk.Text(root, height=8, width=76, state="disabled")
txt_result.pack(pady=(0,8))

frame_actions = tk.Frame(root)
frame_actions.pack(fill="x", pady=(6,0))
tk.Button(frame_actions, text="Copy Result", command=copy_result).pack(side="left")
tk.Button(frame_actions, text="Save Result", command=save_result).pack(side="left", padx=(8,0))
tk.Button(frame_actions, text="Clear", command=clear_all).pack(side="left", padx=(8,0))

# Footer / help
help_text = ("Usage tips: enter text, choose shift (e.g., 3), select Encrypt or Decrypt."
             " Enable 'Also shift digits' when you want digits to rotate 0-9.")
lbl_help = tk.Label(root, text=help_text, fg="gray")
lbl_help.pack(anchor="w", pady=(10,0))

root.mainloop()
