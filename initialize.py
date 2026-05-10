from database.db_manager import DBManager

def main():
    DBManager.initialize_database()
    print("Database initialized successfully.")

if __name__ == "__main__":
    main()