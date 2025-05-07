import os
from cryptography.fernet import Fernet

# File paths
_KEY_FILE = 'secret.key'
_SCORE_FILE = 'score.dat'

def _generate_key():
    """Generate and save a new encryption key"""
    key = Fernet.generate_key()
    with open(_KEY_FILE, 'wb') as key_file:
        key_file.write(key)

def _load_key():
    """Load the encryption key, generating one if necessary"""
    if not os.path.exists(_KEY_FILE):
        _generate_key()
    with open(_KEY_FILE, 'rb') as key_file:
        return key_file.read()

def save_score(score: int):
    """
    Encrypt and save the game score.
    Creates the key and file if they don't exist.
    """
    key = _load_key()
    fernet = Fernet(key)
    encrypted_score = fernet.encrypt(str(score).encode())
    with open(_SCORE_FILE, 'wb') as file:
        file.write(encrypted_score)

def load_score() -> int:
    """
    Decrypt and return the game score.
    Initializes score to 0 if file doesn't exist.
    """
    key = _load_key()
    fernet = Fernet(key)

    if not os.path.exists(_SCORE_FILE):
        save_score(0)
        return 0

    with open(_SCORE_FILE, 'rb') as file:
        encrypted_score = file.read()

    try:
        decrypted_score = fernet.decrypt(encrypted_score)
        return int(decrypted_score.decode())
    except Exception:
        # If decryption fails (e.g. file tampering), reset score
        save_score(0)
        return 0
