# car_rental/database/db_manager.py

import sqlite3

DB_NAME = "car_rental.db"

class DBManager:
    @staticmethod
    def connect():
        return sqlite3.connect(DB_NAME)

    @staticmethod
    def initialize_database():
        with DBManager.connect() as conn:
            cursor = conn.cursor()

            # Users Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE,
                    password TEXT,
                    role TEXT CHECK(role IN ('admin','customer')),
                    name TEXT,
                    email TEXT,
                    contact TEXT
                )
            """)

            # Cars Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS cars (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    make TEXT,
                    model TEXT,
                    price_per_day REAL,
                    is_available INTEGER DEFAULT 1
                )
            """)

            # Rentals Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS rentals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    car_id INTEGER,
                    start_date TEXT,
                    end_date TEXT,
                    return_date TEXT,
                    fine REAL DEFAULT 0,
                    FOREIGN KEY(user_id) REFERENCES users(id),
                    FOREIGN KEY(car_id) REFERENCES cars(id)
                )
            """)

            # Billing Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS bills (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    rental_id INTEGER,
                    base_amount REAL,
                    fine REAL,
                    tax REAL,
                    total REAL,
                    FOREIGN KEY(rental_id) REFERENCES rentals(id)
                )
            """)

            conn.commit()