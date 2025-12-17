import os
import sys
import base64
import logging
import getpass
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidSignature

# --- Configuration ---
LOG_FILE = "encryption.log"
SALT_SIZE = 16  # Bytes for the salt

# --- Logging Setup ---
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def derive_key(password: str, salt: bytes) -> bytes:
    """
    Derives a cryptographically strong key from a password and salt 
    using PBKDF2HMAC.
    """
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,          # Fernet requires a 32-byte key
        salt=salt,
        iterations=100000,  # High iteration count to slow down brute-force
    )
    # Fernet keys must be url-safe base64-encoded
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt_file():
    print("\n--- Encrypt File ---")
    file_path = input("Enter the path of the file to encrypt: ").strip()

    if not os.path.exists(file_path):
        print("Error: File not found.")
        logging.error(f"Encryption failed: File not found - {file_path}")
        return

    password = getpass.getpass("Enter a strong password: ")
    confirm_password = getpass.getpass("Confirm password: ")

    if password != confirm_password:
        print("Error: Passwords do not match.")
        return

    try:
        # 1. Generate a random Salt
        salt = os.urandom(SALT_SIZE)

        # 2. Derive Key
        key = derive_key(password, salt)
        fernet = Fernet(key)

        # 3. Read file data
        with open(file_path, 'rb') as f:
            data = f.read()

        # 4. Encrypt data
        encrypted_data = fernet.encrypt(data)

        # 5. Save Output: Salt + Encrypted Token
        # We prepend the salt to the file so we can read it back during decryption
        output_path = file_path + ".enc"
        with open(output_path, 'wb') as f:
            f.write(salt + encrypted_data)

        print(f"Success! Encrypted file saved as: {output_path}")
        logging.info(f"File encrypted successfully: {file_path} -> {output_path}")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        logging.error(f"Encryption error: {e}")

def decrypt_file():
    print("\n--- Decrypt File ---")
    file_path = input("Enter the path of the .enc file: ").strip()

    if not os.path.exists(file_path):
        print("Error: File not found.")
        logging.error(f"Decryption failed: File not found - {file_path}")
        return
    
    # Simple validation to check extension
    if not file_path.endswith(".enc"):
        print("Warning: File does not have .enc extension.")

    password = getpass.getpass("Enter the password: ")

    try:
        with open(file_path, 'rb') as f:
            # 1. Read the Salt (first 16 bytes)
            salt = f.read(SALT_SIZE)
            # 2. Read the rest (the actual encrypted token)
            encrypted_data = f.read()

        # 3. Derive Key (must use same Salt and Password)
        key = derive_key(password, salt)
        fernet = Fernet(key)

        # 4. Decrypt
        decrypted_data = fernet.decrypt(encrypted_data)

        # 5. Save Output
        # Remove .enc extension for output, or prepend 'decoded_'
        if file_path.endswith(".enc"):
            original_path = file_path[:-4] 
        else:
            original_path = "decoded_" + os.path.basename(file_path)

        with open(original_path, 'wb') as f:
            f.write(decrypted_data)

        print(f"Success! Decrypted file saved as: {original_path}")
        logging.info(f"File decrypted successfully: {file_path}")

    except InvalidToken:
        print("Error: Invalid password or corrupted file.")
        logging.warning(f"Decryption failed: Invalid password/token for {file_path}")
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        logging.error(f"Decryption error: {e}")

def main_menu():
    while True:
        print("\n=== Secure File Encryption Tool ===")
        print("1. Encrypt a File")
        print("2. Decrypt a File")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':
            encrypt_file()
        elif choice == '2':
            decrypt_file()
        elif choice == '3':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    # Ensure logs are handled cleanly
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Exiting.")
        sys.exit()