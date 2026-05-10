# car_rental/services/car_service.py

from database.db_manager import DBManager
from utils.input_validation import get_input_with_retry

class CarService:
    def view_cars(self):
        try:
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, make, model, price_per_day, is_available FROM cars")
                cars = cursor.fetchall()

                print("\n--- All Cars ---")
                if not cars:
                    print("No cars found.")
                for c in cars:
                    status = "Available" if c[4] else "Rented"
                    print(f"ID: {c[0]}, {c[1]} {c[2]}, Price/Day: {c[3]}, Status: {status}")
        except Exception as e:
            print(f"Error viewing cars: {e}")

    def add_car(self):
        try:
            make = get_input_with_retry("Enter car make: ")
            model = get_input_with_retry("Enter model: ")
            price = get_input_with_retry("Enter price/day: ", float)

            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO cars (make, model, price_per_day) VALUES (?, ?, ?)", (make, model, price))
                conn.commit()
                print("Car added successfully.")
        except Exception as e:
            print(f"Error adding car: {e}")

    def update_car(self):
        try:
            car_id = get_input_with_retry("Enter car ID to update: ", int)
            price = get_input_with_retry("New price/day: ", float)
            avail = get_input_with_retry("Available? (1=Yes, 0=No): ", int)

            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("UPDATE cars SET price_per_day=?, is_available=? WHERE id=?", (price, avail, car_id))
                if cursor.rowcount == 0:
                    print("Car ID not found.")
                else:
                    conn.commit()
                    print("Car updated successfully.")
        except Exception as e:
            print(f"Error updating car: {e}")

    def remove_car(self):
        try:
            car_id = get_input_with_retry("Enter car ID to remove: ", int)

            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM cars WHERE id=?", (car_id,))
                if cursor.rowcount == 0:
                    print("Car ID not found.")
                else:
                    conn.commit()
                    print("Car removed.")
        except Exception as e:
            print(f"Error removing car: {e}")
