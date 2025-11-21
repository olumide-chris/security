import os
import base64
import secrets
import string
import tkinter as tk
from tkinter import messagebox
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

# Function to generate a random password
def generate_password(length=32):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for i in range(length))

# Function to derive a key from a password
def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return kdf.derive(password.encode())

# Function to encrypt plaintext
def encrypt(plaintext: str, password: str) -> str:
    salt = os.urandom(16)
    key = derive_key(password, salt)
    iv = os.urandom(12)  # GCM mode requires a 12-byte IV
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(plaintext.encode()) + encryptor.finalize()
    return base64.b64encode(salt + iv + ciphertext + encryptor.tag).decode()

# Function to decrypt ciphertext
def decrypt(ciphertext: str, password: str) -> str:
    data = base64.b64decode(ciphertext)
    salt = data[:16]
    iv = data[16:28]
    tag = data[-16:]
    ciphertext = data[28:-16]
    key = derive_key(password, salt)
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv, tag), backend=default_backend())
    decryptor = cipher.decryptor()
    plaintext = decryptor.update(ciphertext) + decryptor.finalize()
    return plaintext.decode()

# GUI Application
class AESApp:
    def __init__(self, master):
        self.master = master
        master.title("AES-256 GCM Encryption/Decryption")

        self.label = tk.Label(master, text="Enter text:")
        self.label.pack()

        self.text_entry = tk.Text(master, height=10, width=50)
        self.text_entry.pack()

        self.password_label = tk.Label(master, text="Password:")
        self.password_label.pack()

        self.password_entry = tk.Entry(master, show='', width=50)
        self.password_entry.pack()

        self.generate_button = tk.Button(master, text="Generate Password", command=self.generate_password)
        self.generate_button.pack()

        self.encrypt_button = tk.Button(master, text="Encrypt", command=self.encrypt_text)
        self.encrypt_button.pack()

        self.decrypt_button = tk.Button(master, text="Decrypt", command=self.decrypt_text)
        self.decrypt_button.pack()

        self.result_label = tk.Label(master, text="Result:")
        self.result_label.pack()

        self.result_text = tk.Text(master, height=10, width=50)
        self.result_text.pack()

    def generate_password(self):
        password = generate_password()
        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)

    def encrypt_text(self):
        plaintext = self.text_entry.get("1.0", tk.END).strip()
        password = self.password_entry.get().strip()
        if plaintext and password:
            ciphertext = encrypt(plaintext, password)
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert(tk.END, ciphertext)
        else:
            messagebox.showwarning("Input Error", "Please enter text and password.")

    def decrypt_text(self):
        ciphertext = self.text_entry.get("1.0", tk.END).strip()
        password = self.password_entry.get().strip()
        if ciphertext and password:
            try:
                plaintext = decrypt(ciphertext, password)
                self.result_text.delete("1.0", tk.END)
                self.result_text.insert(tk.END, plaintext)
            except Exception as e:
                messagebox.showerror("Decryption Error", "Invalid ciphertext or password.")
        else:
            messagebox.showwarning("Input Error", "Please enter ciphertext and password.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AESApp(root)
    root.mainloop()