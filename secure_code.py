import os
import sqlite3
import logging

# 1. FIX: Fetch secret key dynamically from the system environment
SECRET_KEY = os.environ.get("APP_SECRET_KEY")

# Initialize secure system logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fetch_user_profile_secure(username, user_id):
    # 2. FIX: Weak Input Validation - Ensure ID is strictly a number
    try:
        safe_id = int(user_id)
    except (ValueError, TypeError):
        return "Invalid input format provided.", 400

    try:
        conn = sqlite3.connect('app_database.db')
        cursor = conn.cursor()
        
        # 3. FIX: Parameterized Query using '?' placeholders to stop SQLi
        query = "SELECT * FROM users WHERE id = ? AND name = ?"
        cursor.execute(query, (safe_id, username))
        
        return cursor.fetchall()
        
    except sqlite3.Error as database_error:
        # 4. FIX: Log the scary system details internally for developers
        logger.error(f"Database error details: {database_error}")
        # Return a polite, generic message to the end-user
        return "A database error occurred. Please try again later.", 500