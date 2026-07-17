import sqlite3

# 1. Hardcoded Secret Key
SECRET_KEY = "codealpha_internship_super_secret_key"

def fetch_user_profile(username, user_id):
    try:
        conn = sqlite3.connect('app_database.db')
        cursor = conn.cursor()
        
        # 2. SQL Injection flaw via string formatting
        query = f"SELECT * FROM users WHERE id = {user_id} AND name = '{username}'"
        cursor.execute(query)
        
        return cursor.fetchall()
    except Exception as error:
        # 3. Poor Error Handling leaking raw system details
        return f"Database failed with error: {str(error)}"