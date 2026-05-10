# car_rental/services/rental_service.py

from datetime import datetime
from database.db_manager import DBManager
from utils.input_validation import get_input_with_retry
import os

class RentalService:
    def __init__(self, user):
        self.user = user
        if not os.path.exists("receipts"):
            os.makedirs("receipts")

    def customer_menu(self):
        while True:
            try:
                print("\n--- Customer Panel ---")
                print("1. View Available Cars")
                print("2. Book a Car")
                print("3. Return Car")
                print("4. View My Rentals")
                print("0. Logout")

                choice = get_input_with_retry("Enter choice: ", int)
                if choice == 1:
                    self.view_available_cars()
                elif choice == 2:
                    self.book_car()
                elif choice == 3:
                    self.return_car()
                elif choice == 4:
                    self.view_user_rentals()
                elif choice == 0:
                    break
                else:
                    print("Invalid choice.")
            except Exception as e:
                print(f"Error in customer menu: {e}")

    def view_available_cars(self):
        try:
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, make, model, price_per_day FROM cars WHERE is_available=1")
                cars = cursor.fetchall()
                if not cars:
                    print("No cars available.")
                else:
                    for car in cars:
                        print(f"ID: {car[0]}, {car[1]} {car[2]}, ¥{car[3]}/day")
        except Exception as e:
            print(f"Error viewing available cars: {e}")

    def book_car(self):
        try:
            self.view_available_cars()
            car_id = get_input_with_retry("Enter Car ID to book: ", int)
            start = get_input_with_retry("Enter start date (YYYY-MM-DD): ")
            end = get_input_with_retry("Enter end date (YYYY-MM-DD): ")

            start_date = datetime.strptime(start, "%Y-%m-%d")
            end_date = datetime.strptime(end, "%Y-%m-%d")
            if end_date < start_date:
                print("End date cannot be before start date.")
                return

            days = (end_date - start_date).days + 1

            with DBManager.connect() as conn:
                cursor = conn.cursor()

                # Check overlapping rentals for this car
                cursor.execute("""SELECT COUNT(*) FROM rentals 
                                  WHERE car_id=? AND 
                                  ((? BETWEEN start_date AND end_date) OR 
                                   (? BETWEEN start_date AND end_date))""",
                               (car_id, start, end))
                overlap = cursor.fetchone()[0]

                if overlap > 0:
                    print("Car already booked for that date range.")
                    return

                # Insert rental record
                cursor.execute("""INSERT INTO rentals (user_id, car_id, start_date, end_date) 
                                  VALUES (?, ?, ?, ?)""",
                               (self.user["id"], car_id, start, end))

                cursor.execute("UPDATE cars SET is_available=0 WHERE id=?", (car_id,))
                conn.commit()

                # Generate booking receipt
                base_amount = days * cursor.execute("SELECT price_per_day FROM cars WHERE id=?", (car_id,)).fetchone()[0]
                tax = base_amount * 0.1
                total = base_amount + tax
                receipt_text = (
                    f"Receipt for Booking\n"
                    f"User: {self.user['username']}\n"
                    f"Car ID: {car_id}\n"
                    f"Start Date: {start}\n"
                    f"End Date: {end}\n"
                    f"Days: {days}\n"
                    f"Base Amount: ¥{base_amount:.2f}\n"
                    f"Tax (10%): ¥{tax:.2f}\n"
                    f"Total: ¥{total:.2f}\n"
                )
                receipt_path = f"receipts/booking_{self.user['username']}_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"
                with open(receipt_path, "w") as f:
                    f.write(receipt_text)

                print("Booking successful.")
                print(f"Receipt saved to {receipt_path}")

        except Exception as e:
            print(f"Error booking car: {e}")

    def return_car(self):
        try:
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("""SELECT id, car_id, start_date, end_date FROM rentals 
                                  WHERE user_id=? AND return_date IS NULL""", (self.user["id"],))
                rentals = cursor.fetchall()

                if not rentals:
                    print("No active rentals found.")
                    return

                for r in rentals:
                    print(f"Rental ID: {r[0]}, Car ID: {r[1]}, From: {r[2]}, To: {r[3]}")

                rental_id = get_input_with_retry("Enter Rental ID to return: ", int)
                return_date = datetime.today().strftime("%Y-%m-%d")

                cursor.execute("SELECT car_id, start_date, end_date FROM rentals WHERE id=?", (rental_id,))
                rental_data = cursor.fetchone()
                if not rental_data:
                    print("Rental ID not found.")
                    return
                car_id, start_date_str, end_date_str = rental_data

                # Calculate fine
                overdue_days = (datetime.today() - datetime.strptime(end_date_str, "%Y-%m-%d")).days
                fine = max(0, overdue_days * 1000)  # ¥1000 per day fine

                cursor.execute("UPDATE rentals SET return_date=?, fine=? WHERE id=?", (return_date, fine, rental_id))
                cursor.execute("UPDATE cars SET is_available=1 WHERE id=?", (car_id,))

                # Billing
                cursor.execute("SELECT price_per_day FROM cars WHERE id=?", (car_id,))
                rate = cursor.fetchone()[0]
                base_days = (datetime.strptime(end_date_str, "%Y-%m-%d") - datetime.strptime(start_date_str, "%Y-%m-%d")).days + 1
                base_amount = base_days * rate
                tax = base_amount * 0.1
                total = base_amount + fine + tax

                cursor.execute("""INSERT INTO bills (rental_id, base_amount, fine, tax, total) 
                                  VALUES (?, ?, ?, ?, ?)""",
                               (rental_id, base_amount, fine, tax, total))

                # Generate return receipt
                receipt_text = (
                    f"Receipt for Return\n"
                    f"Rental ID: {rental_id}\n"
                    f"Car ID: {car_id}\n"
                    f"User: {self.user['username']}\n"
                    f"Start Date: {start_date_str}\n"
                    f"End Date: {end_date_str}\n"
                    f"Return Date: {return_date}\n"
                    f"Base Amount: ¥{base_amount:.2f}\n"
                    f"Fine: ¥{fine:.2f}\n"
                    f"Tax (10%): ¥{tax:.2f}\n"
                    f"Total: ¥{total:.2f}\n"
                )
                receipt_path = f"receipts/return_{rental_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"
                with open(receipt_path, "w") as f:
                    f.write(receipt_text)

                conn.commit()
                print("Car returned and bill generated.")
                print(f"Receipt saved to {receipt_path}")

        except Exception as e:
            print(f"Error returning car: {e}")

    def view_user_rentals(self):
        try:
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("""SELECT id, car_id, start_date, end_date, return_date, fine 
                                  FROM rentals WHERE user_id=?""", (self.user["id"],))
                rows = cursor.fetchall()
                if not rows:
                    print("No rentals found.")
                else:
                    for row in rows:
                        print(f"Rental ID: {row[0]}, Car: {row[1]}, From: {row[2]}, To: {row[3]}, Returned: {row[4]}, Fine: ¥{row[5]}")
        except Exception as e:
            print(f"Error viewing user rentals: {e}")

    def view_all_rentals(self):
        try:
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM rentals")
                rentals = cursor.fetchall()
                for r in rentals:
                    print(r)
        except Exception as e:
            print(f"Error viewing all rentals: {e}")

    def view_overdue_rentals(self):
        try:
            today = datetime.today().strftime("%Y-%m-%d")
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, user_id, car_id, end_date FROM rentals WHERE return_date IS NULL AND end_date < ?", (today,))
                overdue = cursor.fetchall()
                if not overdue:
                    print("No overdue rentals.")
                else:
                    for row in overdue:
                        print(f"Overdue Rental ID: {row[0]}, User: {row[1]}, Car: {row[2]}, Due: {row[3]}")
        except Exception as e:
            print(f"Error viewing overdue rentals: {e}")
