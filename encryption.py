import hashlib
from cryptography.fernet import Fernet
import os

class EncryptionManager:
    """Manages file encryption, decryption, and integrity checking."""
    
    @staticmethod
    def generate_key():
        """Generates a new Fernet encryption key and returns it as bytes."""
        return Fernet.generate_key()
        
    @staticmethod
    def compute_sha256(filepath):
        """Computes the SHA-256 hash of a file for integrity checking."""
        sha256_hash = hashlib.sha256()
        try:
            with open(filepath, "rb") as f:
                # Read and update hash in chunks
                for byte_block in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(byte_block)
            return sha256_hash.hexdigest()
        except Exception as e:
            raise Exception(f"Failed to compute SHA-256: {str(e)}")

    @staticmethod
    def encrypt_file(input_filepath, output_filepath, key):
        """Encrypts a file using AES via Fernet and the provided key."""
        fernet = Fernet(key)
        try:
            with open(input_filepath, 'rb') as file:
                file_data = file.read()
                
            encrypted_data = fernet.encrypt(file_data)
            
            with open(output_filepath, 'wb') as file:
                file.write(encrypted_data)
                
            return True, "File encrypted successfully."
        except Exception as e:
            return False, f"Encryption failed: {str(e)}"
            
    @staticmethod
    def decrypt_file(input_filepath, output_filepath, key):
        """Decrypts a file using AES via Fernet and the provided key."""
        fernet = Fernet(key)
        try:
            with open(input_filepath, 'rb') as file:
                encrypted_data = file.read()
                
            decrypted_data = fernet.decrypt(encrypted_data)
            
            with open(output_filepath, 'wb') as file:
                file.write(decrypted_data)
                
            return True, "File decrypted successfully."
        except Exception as e:
            return False, f"Decryption failed: {str(e)}"
