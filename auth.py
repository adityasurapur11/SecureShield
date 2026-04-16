import bcrypt
import sqlite3
from database import get_connection, log_activity

class AuthManager:
    """Manages user authentication and session."""
    
    def __init__(self):
        self.current_user = None

    def register_user(self, username, password):
        """Register a new user with bcrypt-hashed password."""
        if not username or not password:
            return False, "Username and password are required."
            
        password_bytes = password.encode('utf-8')
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(password_bytes, salt)
        
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', 
                           (username, password_hash.decode('utf-8')))
            conn.commit()
            return True, "User registered successfully."
        except sqlite3.IntegrityError:
            return False, "Username already exists."
        except Exception as e:
            return False, f"Database error: {str(e)}"
        finally:
            conn.close()

    def login_user(self, username, password):
        """Authenticate user by verifying the password hash."""
        if not username or not password:
            return False, "Username and password are required."
            
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('SELECT password_hash FROM users WHERE username = ?', (username,))
            user_row = cursor.fetchone()
            
            if user_row:
                stored_hash = user_row['password_hash'].encode('utf-8')
                if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
                    self.current_user = username
                    log_activity(username, "User logged in")
                    return True, "Login successful."
                else:
                    return False, "Invalid credentials."
            else:
                return False, "Invalid credentials."
        except Exception as e:
            return False, f"Database error: {str(e)}"
        finally:
            conn.close()
            
    def logout_user(self):
        """Log out the current user."""
        if self.current_user:
            log_activity(self.current_user, "User logged out")
            self.current_user = None
            
    def is_logged_in(self):
        return self.current_user is not None
