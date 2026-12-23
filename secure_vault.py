import base64
from datetime import datetime
import getpass
import json
import os
import sys
<<<<<<< HEAD
import threading
=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


VERSION = 1
SALT_SIZE = 16
NONCE_SIZE = 12
KEY_SIZE = 32
PBKDF2_ITERATIONS = 600_000
<<<<<<< HEAD
LOG_FILE = Path.home() / ".securevault_log.txt"
=======
LOG_FILE = Path("security_log.txt")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def derive_key(password, salt):
    """Derive a 256-bit AES key from a password and random salt."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_SIZE,
        salt=salt,
        iterations=PBKDF2_ITERATIONS,
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt_bytes(data, password, associated_data=b"securevault-v1"):
    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)
    key = derive_key(password, salt)
    ciphertext = AESGCM(key).encrypt(nonce, data, associated_data)

    package = {
        "version": VERSION,
        "algorithm": "AES-256-GCM",
        "kdf": "PBKDF2-HMAC-SHA256",
        "iterations": PBKDF2_ITERATIONS,
        "salt": base64.b64encode(salt).decode("ascii"),
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
    }
    return json.dumps(package, indent=2).encode("utf-8")


def decrypt_bytes(package_bytes, password, associated_data=b"securevault-v1"):
    package = json.loads(package_bytes.decode("utf-8"))
    validate_package(package)

    salt = base64.b64decode(package["salt"])
    nonce = base64.b64decode(package["nonce"])
    ciphertext = base64.b64decode(package["ciphertext"])
    key = derive_key(password, salt)
    return AESGCM(key).decrypt(nonce, ciphertext, associated_data)


def validate_package(package):
<<<<<<< HEAD
    if not isinstance(package, dict):
        raise ValueError("Invalid encrypted package.")

=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
    required_fields = {
        "version",
        "algorithm",
        "kdf",
        "iterations",
        "salt",
        "nonce",
        "ciphertext",
    }
    missing = required_fields - set(package)
    if missing:
        raise ValueError(f"Missing encrypted package fields: {', '.join(sorted(missing))}")

    if package["version"] != VERSION:
        raise ValueError("Unsupported encrypted package version.")
    if package["algorithm"] != "AES-256-GCM":
        raise ValueError("Unsupported encryption algorithm.")
    if package["kdf"] != "PBKDF2-HMAC-SHA256":
        raise ValueError("Unsupported key derivation function.")
    if package["iterations"] != PBKDF2_ITERATIONS:
        raise ValueError("Unsupported PBKDF2 iteration count.")
<<<<<<< HEAD
    if not all(isinstance(package[field], str) for field in ("salt", "nonce", "ciphertext")):
        raise ValueError("Invalid encrypted package.")
=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def read_password(confirm=False):
    password = getpass.getpass("Password: ")
    if not password:
        raise ValueError("Password cannot be empty.")

    if confirm:
        repeated = getpass.getpass("Confirm password: ")
        if password != repeated:
            raise ValueError("Passwords do not match.")

    return password


def encrypt_message():
    message = input("Message to encrypt: ")
    password = read_password(confirm=True)
    encrypted = encrypt_bytes(message.encode("utf-8"), password)

    print("\n--- Encrypted Message ---")
    print(base64.b64encode(encrypted).decode("ascii"))
<<<<<<< HEAD
    write_security_log("message-encrypt", "Encrypted a text message")
=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def decrypt_message():
    encoded = input("Encrypted message: ").strip()
    password = read_password()

    try:
        package = base64.b64decode(encoded)
        plaintext = decrypt_bytes(package, password)
        print("\n--- Decrypted Message ---")
        print(plaintext.decode("utf-8"))
<<<<<<< HEAD
        write_security_log("message-decrypt", "Decrypted a text message")
    except (InvalidTag, ValueError, json.JSONDecodeError, UnicodeDecodeError):
        print("Decryption failed. The password is wrong or the message was modified.")
        write_security_log("message-decrypt-failed", "Wrong password or modified encrypted message")
=======
    except (InvalidTag, ValueError, json.JSONDecodeError, UnicodeDecodeError):
        print("Decryption failed. The password is wrong or the message was modified.")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def encrypt_file():
    source = Path(input("File to encrypt: ").strip()).expanduser()
    if not source.is_file():
        print("File not found.")
        return

    destination_input = input(f"Output file [{source.name}.enc]: ").strip()
    destination = Path(destination_input).expanduser() if destination_input else source.with_name(source.name + ".enc")

<<<<<<< HEAD
    if is_same_file(source, destination):
        print("Output file must be different from the input file.")
        return
    if not confirm_overwrite_cli(destination):
        print("Cancelled.")
        return

=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
    password = read_password(confirm=True)
    encrypted = encrypt_bytes(source.read_bytes(), password, associated_data=source.name.encode("utf-8"))
    destination.write_bytes(encrypted)
    print(f"Encrypted file written to: {destination}")
<<<<<<< HEAD
    write_security_log("file-encrypt", f"Encrypted {source} to {destination}")
=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def decrypt_file():
    source = Path(input("Encrypted file: ").strip()).expanduser()
    if not source.is_file():
        print("File not found.")
        return

    destination_input = input("Output file: ").strip()
    if not destination_input:
        print("Output file is required so decrypted data is not written accidentally.")
        return
    destination = Path(destination_input).expanduser()

    original_name = input("Original filename used during encryption: ").strip()
    if not original_name:
        print("Original filename is required for authenticated decryption.")
        return

<<<<<<< HEAD
    if is_same_file(source, destination):
        print("Output file must be different from the input file.")
        return
    if not confirm_overwrite_cli(destination):
        print("Cancelled.")
        return

=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
    password = read_password()
    try:
        decrypted = decrypt_bytes(source.read_bytes(), password, associated_data=original_name.encode("utf-8"))
        destination.write_bytes(decrypted)
        print(f"Decrypted file written to: {destination}")
<<<<<<< HEAD
        write_security_log("file-decrypt", f"Decrypted {source} to {destination}")
    except (InvalidTag, ValueError, json.JSONDecodeError, UnicodeDecodeError):
        print("Decryption failed. The password, original filename, or encrypted file is wrong.")
        write_security_log("file-decrypt-failed", "Wrong password, filename, or modified file")
=======
    except (InvalidTag, ValueError, json.JSONDecodeError, UnicodeDecodeError):
        print("Decryption failed. The password, original filename, or encrypted file is wrong.")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def audit_package_details(package_bytes):
    package = json.loads(package_bytes.decode("utf-8"))
    validate_package(package)
    salt = base64.b64decode(package["salt"])
    nonce = base64.b64decode(package["nonce"])
    ciphertext = base64.b64decode(package["ciphertext"])

    return {
        "Version": package["version"],
        "Algorithm": package["algorithm"],
        "Key derivation": package["kdf"],
        "PBKDF2 iterations": package["iterations"],
        "Salt size": f"{len(salt)} bytes",
        "Nonce size": f"{len(nonce)} bytes",
        "Ciphertext + tag size": f"{len(ciphertext)} bytes",
        "Tamper detection": "AES-GCM authentication tag is included",
    }


def write_security_log(event, detail):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
<<<<<<< HEAD
    try:
        with LOG_FILE.open("a", encoding="utf-8") as log:
            log.write(f"[{timestamp}] {event}: {detail}\n")
    except OSError:
        pass  # A logging problem must never interrupt encryption or decryption.


def is_same_file(source, destination):
    return destination.exists() and source.samefile(destination)


def confirm_overwrite_cli(destination):
    if not destination.exists():
        return True
    return input(f"Overwrite {destination}? [y/N]: ").strip().lower() == "y"
=======
    LOG_FILE.write_text("", encoding="utf-8") if not LOG_FILE.exists() else None
    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write(f"[{timestamp}] {event}: {detail}\n")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def password_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(char.islower() for char in password) and any(char.isupper() for char in password):
        score += 1
    if any(char.isdigit() for char in password):
        score += 1
    if any(not char.isalnum() for char in password):
        score += 1

    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


def audit_encrypted_package():
    path = input("Encrypted package file to audit, or press Enter for message text: ").strip()
    try:
        if path:
            package_bytes = Path(path).expanduser().read_bytes()
        else:
            encoded = input("Encrypted message: ").strip()
            package_bytes = base64.b64decode(encoded)

        details = audit_package_details(package_bytes)

        print("\n--- Security Audit ---")
        for label, value in details.items():
            print(f"{label}: {value}")
<<<<<<< HEAD
        write_security_log("audit", "Audited encrypted package")
    except (OSError, ValueError, json.JSONDecodeError, UnicodeDecodeError):
        print("Audit failed. The input is not a valid SecureVault package.")
        write_security_log("audit-failed", "Invalid encrypted package")
=======
    except (OSError, ValueError, json.JSONDecodeError, UnicodeDecodeError):
        print("Audit failed. The input is not a valid SecureVault package.")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca


def main():
    actions = {
        "1": encrypt_message,
        "2": decrypt_message,
        "3": encrypt_file,
        "4": decrypt_file,
        "5": audit_encrypted_package,
    }

    print("SecureVault - AES-GCM Cybersecurity Project")
    print("1. Encrypt message")
    print("2. Decrypt message")
    print("3. Encrypt file")
    print("4. Decrypt file")
    print("5. Audit encrypted package")

    try:
        choice = input("Choose an option: ").strip()
    except EOFError:
        print("No option provided. Run with --help to see usage.")
        return

    action = actions.get(choice)
    if action:
        try:
            action()
        except EOFError:
            print("Input ended before the operation was complete.")
<<<<<<< HEAD
        except (OSError, ValueError) as error:
            print(error)
            write_security_log("operation-failed", str(error))
=======
        except ValueError as error:
            print(error)
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
    else:
        print("Invalid option.")


def print_usage():
    print("Usage: python3 secure_vault.py [--cli]")
    print()
    print("Run without arguments to open the desktop GUI.")
    print("Run with --cli to use the interactive command-line menu.")


class SecureVaultGUI:
    def __init__(self, root):
        self.root = root
<<<<<<< HEAD
        self.busy = False
=======
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
        self.root.title("SecureVault")
        self.root.geometry("920x680")
        self.root.minsize(800, 580)

        style = ttk.Style()
        style.configure("TButton", padding=6)
        style.configure("TLabel", padding=(0, 3))

        header = ttk.Frame(root, padding=(12, 10, 12, 0))
        header.pack(fill="x")
        ttk.Label(header, text="SecureVault", font=("TkDefaultFont", 16, "bold")).pack(side="left")

        self.progress = ttk.Progressbar(header, mode="indeterminate", length=160)
        self.progress.pack(side="right", padx=12)

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=12, pady=8)

        self.encrypt_message_tab = ttk.Frame(notebook, padding=12)
        self.decrypt_message_tab = ttk.Frame(notebook, padding=12)
        self.encrypt_file_tab = ttk.Frame(notebook, padding=12)
        self.decrypt_file_tab = ttk.Frame(notebook, padding=12)
        self.audit_tab = ttk.Frame(notebook, padding=12)
        self.log_tab = ttk.Frame(notebook, padding=12)

        notebook.add(self.encrypt_message_tab, text="Encrypt Message")
        notebook.add(self.decrypt_message_tab, text="Decrypt Message")
        notebook.add(self.encrypt_file_tab, text="Encrypt File")
        notebook.add(self.decrypt_file_tab, text="Decrypt File")
        notebook.add(self.audit_tab, text="Audit")
        notebook.add(self.log_tab, text="Log")

        self.build_encrypt_message_tab()
        self.build_decrypt_message_tab()
        self.build_encrypt_file_tab()
        self.build_decrypt_file_tab()
        self.build_audit_tab()
        self.build_log_tab()

    def build_encrypt_message_tab(self):
        self.encrypt_plain = self.text_box(self.encrypt_message_tab, "Plaintext message", 0)
        self.encrypt_password, self.encrypt_strength = self.password_row(self.encrypt_message_tab, "Password", 1, show_strength=True)
        self.encrypt_confirm = self.password_row(self.encrypt_message_tab, "Confirm password", 2)

        buttons = ttk.Frame(self.encrypt_message_tab)
        buttons.grid(row=3, column=0, sticky="ew", pady=8)
        ttk.Button(buttons, text="Encrypt Message", command=self.gui_encrypt_message).pack(side="left")
        ttk.Button(buttons, text="Clear", command=self.clear_encrypt_message_fields).pack(side="left", padx=8)
        ttk.Button(buttons, text="Copy Output", command=lambda: self.copy_text(self.encrypt_output)).pack(side="left")
        ttk.Button(buttons, text="Save Output", command=self.save_encrypted_message).pack(side="left", padx=8)

        self.encrypt_output = self.text_box(self.encrypt_message_tab, "Encrypted output", 4)
        self.encrypt_message_tab.columnconfigure(0, weight=1)
        self.encrypt_message_tab.rowconfigure(0, weight=1)
        self.encrypt_message_tab.rowconfigure(4, weight=1)

    def build_decrypt_message_tab(self):
        self.decrypt_input = self.text_box(self.decrypt_message_tab, "Encrypted message", 0)
        self.decrypt_password = self.password_row(self.decrypt_message_tab, "Password", 1)

        buttons = ttk.Frame(self.decrypt_message_tab)
        buttons.grid(row=2, column=0, sticky="ew", pady=8)
        ttk.Button(buttons, text="Decrypt Message", command=self.gui_decrypt_message).pack(side="left")
        ttk.Button(buttons, text="Clear", command=self.clear_decrypt_message_fields).pack(side="left", padx=8)
        ttk.Button(buttons, text="Paste", command=lambda: self.paste_text(self.decrypt_input)).pack(side="left")
        ttk.Button(buttons, text="Load File", command=self.load_encrypted_message).pack(side="left", padx=8)
        ttk.Button(buttons, text="Copy Output", command=lambda: self.copy_text(self.decrypt_output)).pack(side="left")

        self.decrypt_output = self.text_box(self.decrypt_message_tab, "Decrypted output", 3)
        self.decrypt_message_tab.columnconfigure(0, weight=1)
        self.decrypt_message_tab.rowconfigure(0, weight=1)
        self.decrypt_message_tab.rowconfigure(3, weight=1)

    def build_encrypt_file_tab(self):
        self.encrypt_file_source = self.path_row(self.encrypt_file_tab, "Input file", 0, self.choose_encrypt_file_source)
        self.encrypt_file_destination = self.path_row(self.encrypt_file_tab, "Output file", 1, self.choose_encrypt_file_destination)
        self.encrypt_file_password, self.encrypt_file_strength = self.password_row(self.encrypt_file_tab, "Password", 2, show_strength=True)
        self.encrypt_file_confirm = self.password_row(self.encrypt_file_tab, "Confirm password", 3)

        buttons = ttk.Frame(self.encrypt_file_tab)
        buttons.grid(row=4, column=0, sticky="ew", pady=8)
        ttk.Button(buttons, text="Encrypt File", command=self.gui_encrypt_file).pack(side="left")

        self.encrypt_file_tab.columnconfigure(0, weight=1)

    def build_decrypt_file_tab(self):
        self.decrypt_file_source = self.path_row(self.decrypt_file_tab, "Encrypted file", 0, self.choose_decrypt_file_source)
        self.decrypt_file_destination = self.path_row(self.decrypt_file_tab, "Output file", 1, self.choose_decrypt_file_destination)
        self.decrypt_file_original_name = self.entry_row(self.decrypt_file_tab, "Original filename", 2)
        self.decrypt_file_password = self.password_row(self.decrypt_file_tab, "Password", 3)

        buttons = ttk.Frame(self.decrypt_file_tab)
        buttons.grid(row=4, column=0, sticky="ew", pady=8)
        ttk.Button(buttons, text="Decrypt File", command=self.gui_decrypt_file).pack(side="left")

        self.decrypt_file_tab.columnconfigure(0, weight=1)

    def build_audit_tab(self):
        self.audit_file = self.path_row(self.audit_tab, "Encrypted package file", 0, self.choose_audit_file)
        ttk.Label(self.audit_tab, text="Or paste encrypted message").grid(row=1, column=0, sticky="w")
        self.audit_message = tk.Text(self.audit_tab, height=8, wrap="word")
        self.audit_message.grid(row=2, column=0, sticky="nsew", pady=(0, 8))
        ttk.Button(self.audit_tab, text="Run Audit", command=self.gui_audit).grid(row=3, column=0, sticky="w")
        self.audit_output = self.text_box(self.audit_tab, "Audit results", 4)
        self.audit_tab.columnconfigure(0, weight=1)
        self.audit_tab.rowconfigure(2, weight=1)
        self.audit_tab.rowconfigure(4, weight=1)

    def build_log_tab(self):
        buttons = ttk.Frame(self.log_tab)
        buttons.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ttk.Button(buttons, text="Refresh Log", command=self.refresh_log).pack(side="left")
        self.log_output = self.text_box(self.log_tab, "Security events", 1)
        self.log_tab.columnconfigure(0, weight=1)
        self.log_tab.rowconfigure(1, weight=1)
        self.refresh_log()

    def text_box(self, parent, label, row):
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="nsew", pady=(0, 8))
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)
        ttk.Label(frame, text=label).grid(row=0, column=0, sticky="w")
        text = tk.Text(frame, height=7, wrap="word")
        text.grid(row=1, column=0, sticky="nsew")
        return text

    def entry_row(self, parent, label, row):
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=4)
        frame.columnconfigure(1, weight=1)
        ttk.Label(frame, text=label, width=28).grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frame)
        entry.grid(row=0, column=1, sticky="ew")
        return entry

    def password_row(self, parent, label, row, show_strength=False):
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=4)
        frame.columnconfigure(1, weight=1)
        ttk.Label(frame, text=label, width=28).grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frame, show="*")
        entry.grid(row=0, column=1, sticky="ew")
        visible = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            frame,
            text="Show",
            variable=visible,
            command=lambda: entry.configure(show="" if visible.get() else "*"),
        ).grid(row=0, column=2, padx=(8, 0))

        if show_strength:
            strength = tk.StringVar(value="Strength: -")
            ttk.Label(frame, textvariable=strength, width=16).grid(row=0, column=3, padx=(8, 0), sticky="w")
            entry.bind("<KeyRelease>", lambda _event: strength.set(f"Strength: {password_strength(entry.get())}"))
            return entry, strength

        return entry

    def path_row(self, parent, label, row, command):
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=4)
        frame.columnconfigure(1, weight=1)
        ttk.Label(frame, text=label, width=28).grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frame)
        entry.grid(row=0, column=1, sticky="ew")
        ttk.Button(frame, text="Browse", command=command).grid(row=0, column=2, padx=(8, 0))
        return entry

    def get_text(self, text):
        return text.get("1.0", "end-1c")

    def set_text(self, text, value):
        text.delete("1.0", "end")
        text.insert("1.0", value)

    def copy_text(self, text):
        value = self.get_text(text)
        self.root.clipboard_clear()
        self.root.clipboard_append(value)
        self.root.update_idletasks()

    def paste_text(self, text):
        try:
            self.set_text(text, self.root.clipboard_get())
            self.root.update_idletasks()
        except tk.TclError:
            messagebox.showerror("SecureVault", "Clipboard is empty.")

<<<<<<< HEAD
    def run_task(self, work, on_success, on_error):
        """Run slow work off the GUI thread. Only the GUI thread touches widgets."""
        if self.busy:
            messagebox.showinfo("SecureVault", "Please wait for the current task to finish.")
            return
        self.busy = True
        self.progress.start(12)
        self.root.configure(cursor="watch")
        result = {}

        def worker():
            try:
                result["value"] = work()
            except Exception as error:
                result["error"] = error

        thread = threading.Thread(target=worker)

        def poll():
            if thread.is_alive():
                self.root.after(50, poll)
                return
            self.busy = False
            self.progress.stop()
            self.root.configure(cursor="")
            if "error" in result:
                on_error(result["error"])
            else:
                on_success(result["value"])

        thread.start()
        poll()

    def show_failure(self, event, message):
        self.log_event(event, message)
        messagebox.showerror("SecureVault", message)

    def confirm_destination(self, source, destination):
        if is_same_file(source, destination):
            raise ValueError("Output file must be different from the input file.")
        return not destination.exists() or messagebox.askyesno("SecureVault", f"Overwrite {destination.name}?")
=======
    def start_task(self, value):
        self.progress.start(12)
        self.root.configure(cursor="watch")
        self.root.update_idletasks()

    def finish_task(self, value):
        self.progress.stop()
        self.root.configure(cursor="")
        self.root.update_idletasks()
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca

    def log_event(self, event, detail):
        write_security_log(event, detail)
        if hasattr(self, "log_output"):
            self.refresh_log()

    def require_password(self, entry, confirm_entry=None):
        password = entry.get()
        if not password:
            raise ValueError("Password cannot be empty.")
        if confirm_entry is not None and password != confirm_entry.get():
            raise ValueError("Passwords do not match.")
        return password

    def gui_encrypt_message(self):
        try:
<<<<<<< HEAD
            password = self.require_password(self.encrypt_password, self.encrypt_confirm)
        except ValueError as error:
            self.show_failure("message-encrypt-failed", str(error))
            return
        data = self.get_text(self.encrypt_plain).encode("utf-8")

        def done(encrypted):
            self.set_text(self.encrypt_output, base64.b64encode(encrypted).decode("ascii"))
            self.log_event("message-encrypt", "Encrypted a text message")
            messagebox.showinfo("SecureVault", "Message encrypted.")

        self.run_task(
            lambda: encrypt_bytes(data, password),
            done,
            lambda error: self.show_failure("message-encrypt-failed", str(error) or "Encryption failed."),
        )

    def gui_decrypt_message(self):
        try:
            password = self.require_password(self.decrypt_password)
        except ValueError as error:
            self.show_failure("message-decrypt-failed", str(error))
            return
        encoded = self.get_text(self.decrypt_input).strip()

        def done(plaintext):
            self.set_text(self.decrypt_output, plaintext)
            self.log_event("message-decrypt", "Decrypted a text message")
            messagebox.showinfo("SecureVault", "Message decrypted.")

        self.run_task(
            lambda: decrypt_bytes(base64.b64decode(encoded), password).decode("utf-8"),
            done,
            lambda _error: self.show_failure(
                "message-decrypt-failed", "Decryption failed. The password is wrong or the message was modified."
            ),
        )
=======
            self.start_task("Encrypting message...")
            password = self.require_password(self.encrypt_password, self.encrypt_confirm)
            encrypted = encrypt_bytes(self.get_text(self.encrypt_plain).encode("utf-8"), password)
            self.set_text(self.encrypt_output, base64.b64encode(encrypted).decode("ascii"))
            self.log_event("message-encrypt", "Encrypted a text message")
            self.finish_task("Message encrypted.")
            messagebox.showinfo("SecureVault", "Message encrypted.")
        except ValueError as error:
            self.finish_task("Message encryption failed.")
            self.log_event("message-encrypt-failed", str(error))
            messagebox.showerror("SecureVault", str(error))

    def gui_decrypt_message(self):
        try:
            self.start_task("Decrypting message...")
            password = self.require_password(self.decrypt_password)
            package = base64.b64decode(self.get_text(self.decrypt_input).strip())
            plaintext = decrypt_bytes(package, password).decode("utf-8")
            self.set_text(self.decrypt_output, plaintext)
            self.log_event("message-decrypt", "Decrypted a text message")
            self.finish_task("Message decrypted.")
            messagebox.showinfo("SecureVault", "Message decrypted.")
        except (InvalidTag, ValueError, json.JSONDecodeError, UnicodeDecodeError):
            self.finish_task("Message decryption failed.")
            self.log_event("message-decrypt-failed", "Wrong password or modified encrypted message")
            messagebox.showerror("SecureVault", "Decryption failed. The password is wrong or the message was modified.")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca

    def clear_encrypt_message_fields(self):
        self.set_text(self.encrypt_plain, "")
        self.set_text(self.encrypt_output, "")
        self.encrypt_password.delete(0, "end")
        self.encrypt_confirm.delete(0, "end")

    def clear_decrypt_message_fields(self):
        self.set_text(self.decrypt_input, "")
        self.set_text(self.decrypt_output, "")
        self.decrypt_password.delete(0, "end")

    def save_encrypted_message(self):
        path = filedialog.asksaveasfilename(defaultextension=".securemsg", filetypes=[("Secure messages", "*.securemsg"), ("All files", "*.*")])
        if path:
<<<<<<< HEAD
            try:
                Path(path).write_text(self.get_text(self.encrypt_output), encoding="utf-8")
            except OSError as error:
                self.show_failure("message-save-failed", str(error))
                return
=======
            Path(path).write_text(self.get_text(self.encrypt_output), encoding="utf-8")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
            self.log_event("message-save", f"Saved encrypted message to {path}")

    def load_encrypted_message(self):
        path = filedialog.askopenfilename(filetypes=[("Secure messages", "*.securemsg"), ("All files", "*.*")])
        if path:
<<<<<<< HEAD
            try:
                self.set_text(self.decrypt_input, Path(path).read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError) as error:
                self.show_failure("message-load-failed", str(error))
                return
=======
            self.set_text(self.decrypt_input, Path(path).read_text(encoding="utf-8"))
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
            self.log_event("message-load", f"Loaded encrypted message from {path}")

    def choose_encrypt_file_source(self):
        path = filedialog.askopenfilename()
        if path:
            self.encrypt_file_source.delete(0, "end")
            self.encrypt_file_source.insert(0, path)
<<<<<<< HEAD
            self.encrypt_file_destination.delete(0, "end")
            self.encrypt_file_destination.insert(0, path + ".enc")
=======
            if not self.encrypt_file_destination.get():
                self.encrypt_file_destination.insert(0, path + ".enc")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca

    def choose_encrypt_file_destination(self):
        path = filedialog.asksaveasfilename()
        if path:
            self.encrypt_file_destination.delete(0, "end")
            self.encrypt_file_destination.insert(0, path)

    def choose_decrypt_file_source(self):
        path = filedialog.askopenfilename()
        if path:
            self.decrypt_file_source.delete(0, "end")
            self.decrypt_file_source.insert(0, path)

    def choose_decrypt_file_destination(self):
        path = filedialog.asksaveasfilename()
        if path:
            self.decrypt_file_destination.delete(0, "end")
            self.decrypt_file_destination.insert(0, path)

    def gui_encrypt_file(self):
        try:
<<<<<<< HEAD
=======
            self.start_task("Encrypting file...")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
            source = Path(self.encrypt_file_source.get()).expanduser()
            destination_text = self.encrypt_file_destination.get().strip()
            if not source.is_file():
                raise ValueError("Input file not found.")
            if not destination_text:
                raise ValueError("Output file is required.")
            destination = Path(destination_text).expanduser()
            password = self.require_password(self.encrypt_file_password, self.encrypt_file_confirm)
<<<<<<< HEAD
            if not self.confirm_destination(source, destination):
                return
        except (OSError, ValueError) as error:
            self.show_failure("file-encrypt-failed", str(error))
            return

        def work():
            encrypted = encrypt_bytes(source.read_bytes(), password, associated_data=source.name.encode("utf-8"))
            destination.write_bytes(encrypted)

        def done(_value):
            self.log_event("file-encrypt", f"Encrypted {source} to {destination}")
            messagebox.showinfo("SecureVault", "File encrypted.")

        self.run_task(work, done, lambda error: self.show_failure("file-encrypt-failed", str(error) or "Encryption failed."))

    def gui_decrypt_file(self):
        try:
=======
            encrypted = encrypt_bytes(source.read_bytes(), password, associated_data=source.name.encode("utf-8"))
            destination.write_bytes(encrypted)
            self.log_event("file-encrypt", f"Encrypted {source} to {destination}")
            self.finish_task("File encrypted.")
            messagebox.showinfo("SecureVault", "File encrypted.")
        except (OSError, ValueError) as error:
            self.finish_task("File encryption failed.")
            self.log_event("file-encrypt-failed", str(error))
            messagebox.showerror("SecureVault", str(error))

    def gui_decrypt_file(self):
        try:
            self.start_task("Decrypting file...")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
            source = Path(self.decrypt_file_source.get()).expanduser()
            destination_text = self.decrypt_file_destination.get().strip()
            original_name = self.decrypt_file_original_name.get().strip()
            if not source.is_file():
                raise ValueError("Input file not found.")
            if not destination_text:
                raise ValueError("Output file is required.")
<<<<<<< HEAD
            if not original_name:
                raise ValueError("Original filename is required.")
            destination = Path(destination_text).expanduser()
            password = self.require_password(self.decrypt_file_password)
            if not self.confirm_destination(source, destination):
                return
        except (OSError, ValueError) as error:
            self.show_failure("file-decrypt-failed", str(error))
            return

        def work():
            decrypted = decrypt_bytes(source.read_bytes(), password, associated_data=original_name.encode("utf-8"))
            destination.write_bytes(decrypted)

        def done(_value):
            self.log_event("file-decrypt", f"Decrypted {source} to {destination}")
            messagebox.showinfo("SecureVault", "File decrypted.")

        def failed(error):
            message = str(error) or "Decryption failed. The password, original filename, or encrypted file is wrong."
            self.show_failure("file-decrypt-failed", message)

        self.run_task(work, done, failed)
=======
            destination = Path(destination_text).expanduser()
            if not original_name:
                raise ValueError("Original filename is required.")
            password = self.require_password(self.decrypt_file_password)
            decrypted = decrypt_bytes(source.read_bytes(), password, associated_data=original_name.encode("utf-8"))
            destination.write_bytes(decrypted)
            self.log_event("file-decrypt", f"Decrypted {source} to {destination}")
            self.finish_task("File decrypted.")
            messagebox.showinfo("SecureVault", "File decrypted.")
        except (InvalidTag, OSError, ValueError, json.JSONDecodeError, UnicodeDecodeError) as error:
            message = str(error) or "Decryption failed. The password, original filename, or encrypted file is wrong."
            self.finish_task("File decryption failed.")
            self.log_event("file-decrypt-failed", message)
            messagebox.showerror("SecureVault", message)
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca

    def choose_audit_file(self):
        path = filedialog.askopenfilename()
        if path:
            self.audit_file.delete(0, "end")
            self.audit_file.insert(0, path)

    def gui_audit(self):
        try:
<<<<<<< HEAD
=======
            self.start_task("Running audit...")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
            path = self.audit_file.get().strip()
            if path:
                package_bytes = Path(path).expanduser().read_bytes()
            else:
                package_bytes = base64.b64decode(self.get_text(self.audit_message).strip())
            details = audit_package_details(package_bytes)
            output = "\n".join(f"{label}: {value}" for label, value in details.items())
            self.set_text(self.audit_output, output)
            self.log_event("audit", "Audited encrypted package")
<<<<<<< HEAD
        except (OSError, ValueError, json.JSONDecodeError, UnicodeDecodeError):
=======
            self.finish_task("Audit complete.")
        except (OSError, ValueError, json.JSONDecodeError, UnicodeDecodeError):
            self.finish_task("Audit failed.")
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
            self.log_event("audit-failed", "Invalid encrypted package")
            messagebox.showerror("SecureVault", "Audit failed. The input is not a valid SecureVault package.")

    def refresh_log(self):
        if not hasattr(self, "log_output"):
            return
        if LOG_FILE.exists():
<<<<<<< HEAD
            try:
                self.set_text(self.log_output, LOG_FILE.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                self.set_text(self.log_output, "Could not read the security log.")
=======
            self.set_text(self.log_output, LOG_FILE.read_text(encoding="utf-8"))
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
        else:
            self.set_text(self.log_output, "")

def launch_gui():
    root = tk.Tk()
    SecureVaultGUI(root)
    root.mainloop()


if __name__ == "__main__":
    if "--help" in sys.argv or "-h" in sys.argv:
        print_usage()
    elif "--cli" in sys.argv:
        main()
    else:
        launch_gui()
