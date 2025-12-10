import tkinter as tk
from tkinter import ttk, messagebox
from collections import Counter

# ---------------- Core Caesar Cipher Logic ---------------- #

def encrypt(text, shift):
    """Encrypt the text by shifting letters forward."""
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result


def decrypt(text, shift):
    """Decrypt the text by reversing the shift."""
    return encrypt(text, -shift)


def frequency_analysis_decrypt(ciphertext):
    """Automatically detect the key using frequency analysis."""
    filtered_text = [ch.upper() for ch in ciphertext if ch.isalpha()]
    if not filtered_text:
        return "No alphabetic characters found!"

    frequency = Counter(filtered_text)
    most_common_letter, _ = frequency.most_common(1)[0]

    # Assume the most common letter corresponds to 'E'
    estimated_shift = (ord(most_common_letter) - ord('E')) % 26
    decrypted_text = decrypt(ciphertext, estimated_shift)

    result = f"Most common letter: '{most_common_letter}'\nEstimated shift: {estimated_shift}\n\nDecrypted message:\n{decrypted_text}"
    return result


# ---------------- Tkinter GUI Setup ---------------- #

def on_encrypt():
    text = message_entry.get("1.0", tk.END).strip()
    shift_str = shift_entry.get().strip()

    if not shift_str.isdigit():
        messagebox.showerror("Invalid Input", "Please enter a valid integer for shift value.")
        return

    shift = int(shift_str)
    encrypted = encrypt(text, shift)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, encrypted)


def on_decrypt():
    text = message_entry.get("1.0", tk.END).strip()
    shift_str = shift_entry.get().strip()

    if not shift_str.isdigit():
        messagebox.showerror("Invalid Input", "Please enter a valid integer for shift value.")
        return

    shift = int(shift_str)
    decrypted = decrypt(text, shift)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, decrypted)


def on_auto_decrypt():
    text = message_entry.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Empty Input", "Please enter some text to decrypt.")
        return

    result = frequency_analysis_decrypt(text)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)


# ---------------- Build the GUI ---------------- #

root = tk.Tk()
root.title("Caesar Cipher Tool")
root.geometry("600x480")
root.resizable(False, False)

# Title
title_label = ttk.Label(root, text="Caesar Cipher Encryption Tool", font=("Segoe UI", 16, "bold"))
title_label.pack(pady=10)

# Input frame
input_frame = ttk.LabelFrame(root, text="Input Message", padding=10)
input_frame.pack(fill="x", padx=20, pady=5)

message_entry = tk.Text(input_frame, height=6, wrap="word", font=("Consolas", 11))
message_entry.pack(fill="x")

# Shift input
shift_frame = ttk.Frame(root)
shift_frame.pack(fill="x", padx=20, pady=5)

ttk.Label(shift_frame, text="Shift Value:", font=("Segoe UI", 11)).pack(side="left", padx=(0, 5))
shift_entry = ttk.Entry(shift_frame, width=10)
shift_entry.pack(side="left")

# Buttons
button_frame = ttk.Frame(root)
button_frame.pack(pady=10)

encrypt_btn = ttk.Button(button_frame, text="Encrypt", command=on_encrypt)
encrypt_btn.grid(row=0, column=0, padx=10)

decrypt_btn = ttk.Button(button_frame, text="Decrypt", command=on_decrypt)
decrypt_btn.grid(row=0, column=1, padx=10)

auto_btn = ttk.Button(button_frame, text="Auto Decrypt (Frequency Analysis)", command=on_auto_decrypt)
auto_btn.grid(row=0, column=2, padx=10)

# Output frame
output_frame = ttk.LabelFrame(root, text="Output", padding=10)
output_frame.pack(fill="both", expand=True, padx=20, pady=10)

output_text = tk.Text(output_frame, height=8, wrap="word", font=("Consolas", 11))
output_text.pack(fill="both", expand=True)

# Footer
footer = ttk.Label(root, text="Developed by Adithya | Caesar Cipher Project", font=("Segoe UI", 9))
footer.pack(side="bottom", pady=5)

root.mainloop()
