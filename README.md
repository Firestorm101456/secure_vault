# SecureVault

SecureVault is a small cybersecurity project that encrypts messages and files with password-based AES-256-GCM encryption.

## Features

- Desktop GUI with tabs for each tool
- Encrypt and decrypt text messages
- Encrypt and decrypt files
- Copy, paste, save, and load encrypted message text
- Show/hide password controls and password strength meters
- Progress/status feedback during encryption tasks
<<<<<<< HEAD
- Security event log in `.securevault_log.txt` in your home folder
- Confirmation before overwriting files
=======
- Security event log in `security_log.txt`
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
- Detect wrong passwords and tampered ciphertext
- Audit encrypted packages to show the algorithm, salt size, nonce size, and key derivation settings

## Security Design

SecureVault uses:

- **AES-256-GCM** for authenticated encryption
- **PBKDF2-HMAC-SHA256** to turn a password into a cryptographic key
- **600,000 PBKDF2 iterations** to slow down password guessing
- **16-byte random salts** so the same password produces different keys
- **12-byte random nonces** as recommended for AES-GCM
- **Authentication tags** from AES-GCM to detect corrupted or modified encrypted data

## Threat Model

SecureVault helps protect against:

- Someone reading stolen encrypted files
- Someone reading encrypted messages without the password
- Someone modifying encrypted data without detection

SecureVault does not protect against:

- Malware or keyloggers on your computer
- Weak passwords
- Someone watching your screen while you type
- Losing the password
- Accidentally sharing decrypted files

## Installation

Install the required Python package:

```bash
<<<<<<< HEAD
python3 -m pip install -r requirements.txt
```

## Run the tests

```bash
python3 -m unittest
=======
python3 -m pip install cryptography
>>>>>>> 66870e0dadd60f8cf0ee0cfeeddc5a6e9b8804ca
```

## Run the GUI

```bash
python3 secure_vault.py
```

The GUI stays open so you can move between message encryption, message decryption, file encryption, file decryption, audit mode, and the security log without restarting the program.

## Run the CLI

```bash
python3 secure_vault.py --cli
```

The CLI is an interactive menu. To print usage information without opening the GUI, run:

```bash
python3 secure_vault.py --help
```

## GUI Tabs

- **Encrypt Message**: encrypt a plaintext message.
- **Decrypt Message**: decrypt an encrypted message.
- **Encrypt File**: encrypt a local file.
- **Decrypt File**: decrypt a local file.
- **Audit**: inspect an encrypted message or encrypted file package.
- **Log**: view security events such as successful encryptions, failed decryptions, and audits.

## Demo Ideas

### Encrypt a message

1. Open the **Encrypt Message** tab.
2. Type a secret message.
3. Enter and confirm a password.
4. Click `Encrypt Message`.
5. Copy the encrypted output or save it as a `.securemsg` file.

### Decrypt a message

1. Open the **Decrypt Message** tab.
2. Paste the encrypted message or load a `.securemsg` file.
3. Enter the same password.
4. Click `Decrypt Message`.

### Show tamper detection

1. Encrypt a message.
2. Change one character in the encrypted output.
3. Try to decrypt it.
4. SecureVault should reject it because AES-GCM detects modification.

### Encrypt a file

1. Open the **Encrypt File** tab.
2. Browse for an input file.
3. Choose an output file ending in `.enc`.
4. Enter and confirm a password.
5. Click `Encrypt File`.

### Decrypt a file

1. Open the **Decrypt File** tab.
2. Choose the encrypted `.enc` file.
3. Choose the output file for the decrypted result.
4. Enter the original filename used during encryption.
5. Enter the password.
6. Click `Decrypt File`.

### View security events

1. Open the **Log** tab.
2. Click `Refresh Log`.
3. Review recent successful operations and failed attempts.

## Project Explanation

This project demonstrates core cybersecurity concepts:

- Confidentiality: encrypted data cannot be read without the password.
- Integrity: AES-GCM detects tampering.
- Key derivation: passwords are not used directly as encryption keys.
- Randomness: salts and nonces make encryption safer and non-repeating.
- Secure failure: wrong passwords and corrupted data fail without exposing plaintext.
