# 🚗 Car Rental System (Python Console App)

A modular and secure Car Rental System developed in Python. This application automates the process of renting cars and provides a comprehensive management interface for administrators.

## 🌟 Key Features
* **Secure Authentication:** Implements password hashing using `bcrypt` to ensure user data security.
* **Dual Access Roles:** * **Admin:** Full access to Add, Update, and Delete cars, and monitor the entire system.
    * **Customer:** Browse available cars, book rentals, and view personal profiles.
* **Modular Codebase:** Follows industry standards by dividing the project into `models`, `services`, `utils`, and `database` directories.
* **Persistent Storage:** Uses SQLite3 database to ensure all data is stored permanently and reliably.

## 📂 Folder Structure
* `main.py`: The entry point of the application.
* `services/`: Contains business logic for Authentication, Admin tasks, and Rental processes.
* `models/`: Defines data structures for Users, Cars, and Rental objects.
* `database/`: Handles database connection and schema management.
* `utils/`: Includes input validation and other helper functions.

## 🛠️ Setup and Installation

Follow these steps to run the project on your local machine:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/dadhikari9804-sys/Car-Rental-System-Python.git](https://github.com/dadhikari9804-sys/Car-Rental-System-Python.git)
   cd Car-Rental-System-Python

2. **Install required libraries:**
   ```bash
   pip install bcrypt
2. **Run the application:**
   ```bash
   python main.py



   Developed by: Dinsh Adhikari
Project Category: Academic Python Project
