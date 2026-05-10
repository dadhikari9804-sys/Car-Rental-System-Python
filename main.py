# main.py

from services.auth_service import AuthService
from services.admin_service import AdminService
from services.rental_service import RentalService
from database.db_manager import DBManager
import os
import traceback

def main():
    try:
        auth_service = AuthService()
        DBManager.initialize_database()

        while True:
            try:
                print("\n--- Car Rental System ---")
                print("1. Login")
                print("2. Register (New Customer)")
                print("0. Exit")

                choice = input("Select option: ")
                if choice == '1':
                    user = auth_service.login()
                    if user:
                        if user['role'] == 'admin':
                            admin_service = AdminService()
                            admin_service.admin_menu()
                        else:
                            rental_service = RentalService(user)
                            rental_service.customer_menu()

                elif choice == '2':
                    print("\n---- Customer Registration ----")
                    username = input("Choose username: ")
                    password = input("Choose password: ")
                    name = input("Your full name: ")
                    email = input("Your email: ")
                    contact = input("Your contact number: ")

                    try:
                        with DBManager.connect() as conn:
                            cursor = conn.cursor()

                            cursor.execute("SELECT id FROM users WHERE username=?", (username,))
                            if cursor.fetchone():
                                print("Username already taken.")
                                continue

                            hashed = auth_service.hash_password(password)
                            cursor.execute("""
                                INSERT INTO users (username, password, role, name, email, contact)
                                VALUES (?, ?, 'customer', ?, ?, ?)
                            """, (username, hashed, name, email, contact))
                            conn.commit()
                            print("Registration successful. You can now log in.")
                    except Exception as db_error:
                        print(f"Database error during registration: {db_error}")

                elif choice == '0':
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice.")

            except Exception as e:
                print(f"Error: {e}")

    except Exception as outer_error:
        print("Critical error during app startup:")
        traceback.print_exc()

if __name__ == "__main__":
    if not os.path.exists("receipts"):
        os.makedirs("receipts")
    main()
