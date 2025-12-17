# Secure File Encryption Tool (CLI)

A robust command-line interface (CLI) tool written in Python to securely encrypt and decrypt files. This project uses industry-standard cryptography practices, including **AES encryption** (via Fernet) and **PBKDF2HMAC** for secure key derivation.

## 📋 Features

* **AES-128 Encryption**: Uses the Fernet symmetric encryption standard (built on top of AES 128-bit in CBC mode with HMAC).
* **Secure Key Derivation**: Uses `PBKDF2HMAC` with SHA256 and a high iteration count (100,000) to protect against brute-force attacks.
* **Unique Salts**: Generates a random 16-byte salt for every encryption operation, ensuring two files encrypted with the same password have different signatures.
* **Data Integrity**: Built-in HMAC checks ensure the file has not been tampered with or corrupted during storage.
* **Logging**: Automatically logs operations (encryption, decryption, errors) to `encryption.log`.
* **User-Friendly CLI**: Simple menu-driven interface.

## 🛠️ Prerequisites

* **Python 3.x** installed on your system.
* **`cryptography`** library.

## 🚀 Installation

1.  **Clone the repository** (or download the source code):
    ```bash
    git clone [https://github.com/your-username/secure-file-encryption.git](https://github.com/your-username/secure-file-encryption.git)
    cd secure-file-encryption
    ```

2.  **Install the required library**:
    ```bash
    pip install cryptography
    ```

## 📖 Usage

Run the script using Python:

```bash
python secure_tool.py
1. Encrypting a File
Select option 1 from the main menu.

Enter the path of the file you wish to encrypt (e.g., secret_document.txt).

Enter a strong password (input is hidden).

The tool generates a new file ending in .enc (e.g., secret_document.txt.enc).

2. Decrypting a File
Select option 2 from the main menu.

Enter the path of the encrypted file (e.g., secret_document.txt.enc).

Enter the original password.

If successful, the tool saves the decrypted file (e.g., secret_document.txt).

🔐 Technical Details
Encryption Process
Salt Generation: A random 16-byte salt is generated using os.urandom.

Key Derivation: The user's password + Salt are passed through PBKDF2HMAC (100,000 iterations) to create a 32-byte url-safe base64 key.

AES Encryption: The file content is encrypted using Fernet.

Storage: The final file structure is [16 bytes Salt] + [Encrypted Data].

Decryption Process
The tool reads the first 16 bytes of the file to retrieve the Salt.

It asks the user for the password.

It re-derives the key using the extracted Salt and the provided password.

It attempts to decrypt the remaining data. If the password is wrong or the file is corrupted, an error is logged.

📄 License
This project is open-source and available under the MIT License.
Would you like me to show you how to initialize the git repository and push this code to GitHub from your terminal?