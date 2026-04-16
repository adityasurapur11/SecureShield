# SecureShield: Python-Based User Authentication and File Encryption System

SecureShield is a Python application offering a user-friendly graphical interface (built with Tkinter) for secure user authentication, file encryption/decryption, and activity logging.

## Folder Structure

```text
SecureShield/
├── auth.py            # Registration, login, and session handling
├── database.py        # SQLite initialization and DB operations
├── encryption.py      # AES encryption/decryption and SHA-256 integrity checks
├── gui.py             # Tkinter graphical user interface classes
├── main.py            # Entry point for the application
├── README.md          # Documentation and execution instructions
└── requirements.txt   # Required Python dependencies
```

## Database Schema (SQLite)

The application automatically creates an SQLite database (`secureshield.db`) with two main tables:

1. **users**
   - `id`: INTEGER PRIMARY KEY AUTOINCREMENT
   - `username`: TEXT UNIQUE NOT NULL
   - `password_hash`: TEXT NOT NULL

2. **activity_logs**
   - `id`: INTEGER PRIMARY KEY AUTOINCREMENT
   - `username`: TEXT NOT NULL
   - `action`: TEXT NOT NULL
   - `timestamp`: DATETIME DEFAULT CURRENT_TIMESTAMP

## Execution Instructions

1. **Install Python:** Ensure you have Python 3.7+ installed.
2. **Install Dependencies:** Open your terminal in the `SecureShield` directory and run:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run Application:** Start the application by running:
   ```bash
   python main.py
   ```
4. **Usage:**
   - Go to "Register" to create a new user.
   - Login with your registered credentials.
   - Use the Dashboard to encrypt files, decrypt them, and view your activity logs.

## Security Features
- **User Authentication:** bcrypt for secure password hashing.
- **File Encryption:** AES encryption utilizing the cryptography library.
- **Integrity Checks:** SHA-256 checking ensures encrypted file data is not corrupted during decryption.
