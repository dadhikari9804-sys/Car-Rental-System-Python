# 🚗 Car Rental Management System (Console-Based, Python + SQLite)

A modular, console-based Python application for managing a car rental business. Built with secure login, role-based features, SQLite database, and CSV/text exports.

---

## ✅ Features

### 🔐 Authentication
- Role-based login (admin / customer)
- Passwords hashed using bcrypt
- 3 login attempts max
- Admin can reset user passwords

### 🛠️ Admin Functions
- Add, update, remove cars
- View all cars and users
- View rental history and overdue rentals
- Export cars/users/rentals to CSV
- Reset any customer’s password

### 🚘 Customer Features
- View available cars
- Book cars with start and end dates
- Return cars with fine if overdue
- View rental history
- Receipt auto-generated on return

### 💾 Data Handling
- SQLite database (`car_rental.db`)
- Text receipt files generated in `receipts/`
- CSV export via admin panel

---

## 🚀 Getting Started

### 1. Install dependencies
```bash
pip install bcrypt

### 2. Run main.py
python main.py

🧠 Notes
	•	Date format required: YYYY-MM-DD
	•	Fine: ¥1000 per overdue day
	•	Tax: 10% of base rental amount