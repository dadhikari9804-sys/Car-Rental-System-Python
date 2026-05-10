# car_rental/utils/file_io.py

import csv
from database.db_manager import DBManager

class FileIO:
    @staticmethod
    def export_data_menu():
        try:
            print("1. Export Cars\n2. Export Users\n3. Export Rentals")
            choice = input("Select option: ")
            if choice == '1':
                FileIO.export_to_csv("cars", ["id", "make", "model", "price_per_day", "is_available"])
            elif choice == '2':
                FileIO.export_to_csv("users", ["id", "username", "role", "name", "email", "contact"])
            elif choice == '3':
                FileIO.export_to_csv("rentals", ["id", "user_id", "car_id", "start_date", "end_date", "return_date", "fine"])
            else:
                print("Invalid choice.")
        except Exception as e:
            print(f"Error in export menu: {e}")

    @staticmethod
    def export_to_csv(table, headers):
        try:
            with DBManager.connect() as conn:
                cursor = conn.cursor()
                cursor.execute(f"SELECT * FROM {table}")
                rows = cursor.fetchall()

                with open(f"{table}_export.csv", "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(headers)
                    writer.writerows(rows)
                print(f"Exported {table} to {table}_export.csv")
        except Exception as e:
            print(f"Error exporting {table}: {e}")
