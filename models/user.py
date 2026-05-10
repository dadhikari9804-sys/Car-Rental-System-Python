# car_rental/models/user.py

class User:
    def __init__(self, id, username, role, name, email, contact):
        self.id = id
        self.username = username
        self.role = role
        self.name = name
        self.email = email
        self.contact = contact