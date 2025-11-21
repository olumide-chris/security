import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password(length=12):
    """Generates a random password of a specified length."""
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def on_generate():
    """Called when the 'Generate' button is pressed."""
    length = int(length_entry.get())
    password = generate_password(length)
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def vigenere_encrypt(plaintext, key):
    """Encrypt plaintext using the Vigenère cipher with the given key."""
    encrypted_text = []
    key_length = len(key)
    key_as_int = [ord(i) for i in key]   # Convert key characters to their Unicode integer values
    plaintext_int = [ord(i) for i in plaintext] # Convert plaintext characters to their Unicode integer values

    for i in range(len(plaintext_int)):
        # Calculate the encrypted character using the Vigenère formula
        value = (plaintext_int[i] + key_as_int[i % key_length]) % 0x110000  # Wrap around the full Unicode range
        encrypted_text.append(chr(value))  # Convert the integer back to a character

    return ''.join(encrypted_text)   # Join the list into a single string and return


def vigenere_decrypt(ciphertext, key):
    """Decrypt ciphertext using the Vigenère cipher with the given key."""
    decrypted_text = []
    key_length = len(key)
    key_as_int = [ord(i) for i in key]   # Convert key characters to their Unicode integer values
    ciphertext_int = [ord(i) for i in ciphertext]   # Convert ciphertext characters to their Unicode integer values


    for i in range(len(ciphertext_int)):
        # Calculate the decrypted character's Unicode value
        value = (ciphertext_int[i] - key_as_int[i % key_length]) % 0x110000  # Wrap around the full Unicode range
        decrypted_text.append(chr(value))     # Convert the Unicode value back to a character


    return ''.join(decrypted_text)     # Join the list of characters into a single string


def encrypt():
    plaintext = plaintext_entry.get("1.0", "end-1c")
    key = key_entry.get()
    if not key:
        messagebox.showerror("Error", "Key is required!")
        return
    encrypted_text = vigenere_encrypt(plaintext, key)
    result_entry.delete("1.0", "end")
    result_entry.insert("end", encrypted_text)


def decrypt():
    ciphertext = plaintext_entry.get("1.0", "end-1c")
    key = key_entry.get()
    if not key:
        messagebox.showerror("Error", "Key is required!")
        return
    decrypted_text = vigenere_decrypt(ciphertext, key)
    result_entry.delete("1.0", "end")
    result_entry.insert("end", decrypted_text)


# Setting up the GUI
root = tk.Tk()
root.title("Vigenère Cipher with Unicode")

# Password length input
length_label = tk.Label(root, text="Password Length:")
length_label.pack()
length_entry = tk.Entry(root)
length_entry.insert(0, "12")  # Default length
length_entry.pack()

# Generate button
generate_button = tk.Button(root, text="Generate", command=on_generate)
generate_button.pack()

# Password output
password_label = tk.Label(root, text="Generated Password:")
password_label.pack()
password_entry = tk.Entry(root, width=50)
password_entry.pack()

# Input fields
tk.Label(root, text="Plaintext / Ciphertext:").pack()
plaintext_entry = tk.Text(root, height=10, width=50)
plaintext_entry.pack()

tk.Label(root, text="Key:").pack()
key_entry = tk.Entry(root, width=50)
key_entry.pack()

# Buttons
encrypt_button = tk.Button(root, text="Encrypt", command=encrypt)
encrypt_button.pack()

decrypt_button = tk.Button(root, text="Decrypt", command=decrypt)
decrypt_button.pack()

# Output field
tk.Label(root, text="Result:").pack()
result_entry = tk.Text(root, height=10, width=50)
result_entry.pack()

# Run the GUI
root.mainloop()