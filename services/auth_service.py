# car_rental/services/auth_service.py

import bcrypt
from database.db_manager import DBManager
from utils.input_validation import get_input_with_retry

class AuthService:
    def login(self):
        try:
            for _ in range(3):
                username = get_input_with_retry("Username: ")
                if username is None:
                    print("Login cancelled.")
                    return None

                password = get_input_with_retry("Password: ", is_password=True)
                if password is None:
                    print("Login cancelled.")
                    return None

                try:
                    with DBManager.connect() as conn:
                        cursor = conn.cursor()
                        cursor.execute("SELECT id, username, password, role, name, email, contact FROM users WHERE username = ?", (username,))
                        row = cursor.fetchone()

                        if row and bcrypt.checkpw(password.encode(), row[2].encode()):
                            print(f"Welcome, {row[4]}!")
                            return {
                                "id": row[0],
                                "username": row[1],
                                "role": row[3],
                                "name": row[4],
                                "email": row[5],
                                "contact": row[6]
                            }
                        else:
                            print("Invalid username or password.\n")
                except Exception as db_error:
                    print(f"Database error during login: {db_error}")
                    return None

            print("Too many failed attempts. Access denied.")
            return None
        except Exception as e:
            print(f"Unexpected error during login: {e}")
            return None

    def hash_password(self, password):
        try:
            return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        except Exception as e:
            print(f"Error hashing password: {e}")
            return None
