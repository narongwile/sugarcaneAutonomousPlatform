# auth/user_manager.py
import hashlib
import secrets
from datetime import datetime, timedelta
import jwt

class UserManager:
    def __init__(self, db_connection):
        self.db = db_connection
        self.secret_key = secrets.token_urlsafe(32)
        self.token_expiry = timedelta(hours=8)  # 8-hour shifts
        
    def setup_user_tables(self):
        """Create user management tables"""
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT NOT NULL,
                role TEXT NOT NULL,
                shift TEXT,
                active BOOLEAN DEFAULT 1,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                last_login DATETIME
            )
        """)
        
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS user_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                token TEXT UNIQUE NOT NULL,
                login_time DATETIME DEFAULT CURRENT_TIMESTAMP,
                logout_time DATETIME,
                ip_address TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS user_actions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                action_type TEXT NOT NULL,
                action_details TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        self.db.commit()
    
    def hash_password(self, password: str) -> str:
        """Hash password using SHA-256 with salt"""
        salt = secrets.token_hex(16)
        pwd_hash = hashlib.sha256((password + salt).encode()).hexdigest()
        return f"{salt}${pwd_hash}"
    
    def verify_password(self, password: str, password_hash: str) -> bool:
        """Verify password against stored hash"""
        try:
            salt, pwd_hash = password_hash.split('$')
            computed_hash = hashlib.sha256((password + salt).encode()).hexdigest()
            return computed_hash == pwd_hash
        except:
            return False
    
    async def authenticate_user(self, username: str, password: str) -> dict:
        """Authenticate user and create session"""
        cursor = self.db.execute(
            "SELECT id, password_hash, full_name, role FROM users WHERE username = ? AND active = 1",
            (username,)
        )
        user = cursor.fetchone()
        
        if not user:
            return None
        
        user_id, password_hash, full_name, role = user
        
        if not self.verify_password(password, password_hash):
            return None
        
        # Create session token
        token = jwt.encode({
            'user_id': user_id,
            'username': username,
            'role': role,
            'exp': datetime.utcnow() + self.token_expiry
        }, self.secret_key, algorithm='HS256')
        
        # Record session
        self.db.execute(
            "INSERT INTO user_sessions (user_id, token) VALUES (?, ?)",
            (user_id, token)
        )
        
        # Update last login
        self.db.execute(
            "UPDATE users SET last_login = ? WHERE id = ?",
            (datetime.now(), user_id)
        )
        
        self.db.commit()
        
        return {
            'user_id': user_id,
            'username': username,
            'full_name': full_name,
            'role': role,
            'token': token
        }
    
    def verify_token(self, token: str) -> dict:
        """Verify JWT token and return user info"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    async def log_user_action(self, user_id: int, action_type: str, details: str):
        """Log user action for audit trail"""
        self.db.execute(
            "INSERT INTO user_actions (user_id, action_type, action_details) VALUES (?, ?, ?)",
            (user_id, action_type, details)
        )
        self.db.commit()