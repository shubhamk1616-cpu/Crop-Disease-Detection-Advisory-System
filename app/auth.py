"""
Authentication & User Database Management System
Includes user registration, login, password hashing, persistent session handling, 
and scan history database tracking.
"""

import sqlite3
import hashlib
import secrets
import os
import time
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

def init_db():
    """Initialize SQLite database tables for users and scan history."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        salt TEXT NOT NULL,
        role TEXT DEFAULT 'farmer',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Create Scan History table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scan_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_email TEXT NOT NULL,
        crop_name TEXT NOT NULL,
        disease_name TEXT NOT NULL,
        confidence REAL NOT NULL,
        advisory_summary TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Create Sessions table for Remember Me tokens
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sessions (
        token TEXT PRIMARY KEY,
        user_email TEXT NOT NULL,
        expires_at INTEGER NOT NULL
    )
    """)
    
    conn.commit()
    conn.close()

def _hash_password(password: str, salt: str = None) -> tuple:
    if not salt:
        salt = secrets.token_hex(16)
    salted = password.encode('utf-8') + salt.encode('utf-8')
    pwd_hash = hashlib.sha256(salted).hexdigest()
    return pwd_hash, salt

def register_user(full_name: str, email: str, password: str) -> dict:
    """Register a new user in SQLite DB."""
    email = email.strip().lower()
    full_name = full_name.strip()
    
    if not email or not password or not full_name:
        return {"success": False, "message": "All fields are required"}
        
    pwd_hash, salt = _hash_password(password)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO users (full_name, email, password_hash, salt) VALUES (?, ?, ?, ?)",
            (full_name, email, pwd_hash, salt)
        )
        conn.commit()
        conn.close()
        return {"success": True, "message": "Registration successful! You can now log in."}
    except sqlite3.IntegrityError:
        conn.close()
        return {"success": False, "message": "User with this email already exists."}

def authenticate_user(email: str, password: str, remember_me: bool = False) -> dict:
    """Authenticate user with email & password, optional remember me persistent token."""
    email = email.strip().lower()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, full_name, password_hash, salt FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    
    if not user:
        conn.close()
        return {"success": False, "message": "Invalid email or password."}
        
    user_id, full_name, stored_hash, salt = user
    pwd_hash, _ = _hash_password(password, salt)
    
    if pwd_hash != stored_hash:
        conn.close()
        return {"success": False, "message": "Invalid email or password."}
        
    # Generate Auth Token
    token = secrets.token_urlsafe(32)
    # Expiry: 30 days if remember_me else 24 hours
    ttl = 30 * 24 * 3600 if remember_me else 24 * 3600
    expires_at = int(time.time()) + ttl
    
    cursor.execute("INSERT INTO sessions (token, user_email, expires_at) VALUES (?, ?, ?)", (token, email, expires_at))
    conn.commit()
    conn.close()
    
    return {
        "success": True,
        "token": token,
        "email": email,
        "full_name": full_name,
        "remember_me": remember_me,
        "message": "Login successful!"
    }

def verify_token(token: str) -> dict:
    """Validate active session token."""
    if not token:
        return {"valid": False}
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT user_email, expires_at FROM sessions WHERE token = ?", (token,))
    row = cursor.fetchone()
    
    if not row:
        conn.close()
        return {"valid": False}
        
    email, expires_at = row
    if int(time.time()) > expires_at:
        cursor.execute("DELETE FROM sessions WHERE token = ?", (token,))
        conn.commit()
        conn.close()
        return {"valid": False, "message": "Session expired"}
        
    cursor.execute("SELECT full_name FROM users WHERE email = ?", (email,))
    u_row = cursor.fetchone()
    conn.close()
    
    return {
        "valid": True,
        "email": email,
        "full_name": u_row[0] if u_row else email
    }

def save_scan_history(email: str, crop_name: str, disease_name: str, confidence: float, advisory_summary: str):
    """Log a completed scan to history."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO scan_history (user_email, crop_name, disease_name, confidence, advisory_summary) VALUES (?, ?, ?, ?, ?)",
        (email, crop_name, disease_name, confidence, advisory_summary)
    )
    conn.commit()
    conn.close()

def get_scan_history(email: str) -> list:
    """Get scan history for user."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, crop_name, disease_name, confidence, advisory_summary, created_at FROM scan_history WHERE user_email = ? ORDER BY id DESC LIMIT 20",
        (email,)
    )
    rows = cursor.fetchall()
    conn.close()
    
    return [
        {
            "id": r[0],
            "crop_name": r[1],
            "disease_name": r[2],
            "confidence": r[3],
            "advisory_summary": r[4],
            "created_at": r[5]
        }
        for r in rows
    ]

# Initialize DB on import
init_db()
