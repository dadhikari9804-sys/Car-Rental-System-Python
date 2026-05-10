import bcrypt
from database.db_manager import DBManager

def create_admin():
    username = "admin"
    password = "admin123"
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    with DBManager.connect() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (username, password, role, name, email, contact)
            VALUES (?, ?, 'admin', 'Admin User', 'admin@example.com', '000-0000')
        """, (username, hashed))
        conn.commit()
        print("Admin user created.")

if __name__ == "__main__":
    create_admin()