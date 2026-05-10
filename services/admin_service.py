# car_rental/services/admin_service.py

from services.car_service import CarService
from services.auth_service import AuthService
from services.rental_service import RentalService
from utils.file_io import FileIO
from utils.input_validation import get_input_with_retry

class AdminService:
    def __init__(self):
        self.car_service = CarService()
        self.auth_service = AuthService()
        self.rental_service = RentalService(None)

    def admin_menu(self):
        while True:
            try:
                print("\n--- Admin Panel ---")
                print("1. View All Vehicles")
                print("2. Add Vehicle")
                print("3. Update Vehicle")
                print("4. Remove Vehicle")
                print("5. View All Customers")
                print("6. View Rentals")
                print("7. Reset Customer Password")
                print("8. View Overdue Rentals")
                print("9. Export Data")
                print("0. Logout")

                choice = get_input_with_retry("Enter your choice: ", int)
                if choice == 1:
                    self.car_service.view_cars()
                elif choice == 2:
                    self.car_service.add_car()
                elif choice == 3:
                    self.car_service.update_car()
                elif choice == 4:
                    self.car_service.remove_car()
                elif choice == 5:
                    self.view_customers()
                elif choice == 6:
                    self.rental_service.view_all_rentals()
                elif choice == 7:
                    self.reset_password()
                elif choice == 8:
                    self.rental_service.view_overdue_rentals()
                elif choice == 9:
                    FileIO.export_data_menu()
                elif choice == 0:
                    print("Logging out...")
                    break
                else:
                    print("Invalid choice.")
            except Exception as e:
                print(f"Error in admin menu: {e}")

    def view_customers(self):
        try:
            from database.db_manager import DBManager
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, username, name, email, contact FROM users WHERE role='customer'")
                rows = cursor.fetchall()
                print("\n--- Customers ---")
                if not rows:
                    print("No customers found.")
                for row in rows:
                    print(f"ID: {row[0]}, Username: {row[1]}, Name: {row[2]}, Email: {row[3]}, Contact: {row[4]}")
        except Exception as e:
            print(f"Error fetching customers: {e}")

    def reset_password(self):
        try:
            username = get_input_with_retry("Enter customer username: ")
            if not username:
                print("Username input cancelled or empty.")
                return

            new_pass = get_input_with_retry("Enter new password: ")
            if not new_pass:
                print("Password input cancelled or empty.")
                return

            hashed = self.auth_service.hash_password(new_pass)
            if not hashed:
                print("Failed to hash new password.")
                return

            from database.db_manager import DBManager
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("UPDATE users SET password=? WHERE username=?", (hashed, username))
                if cursor.rowcount == 0:
                    print("Username not found.")
                else:
                    conn.commit()
                    print("Password reset successful.")
        except Exception as e:
            print(f"Error resetting password: {e}")
