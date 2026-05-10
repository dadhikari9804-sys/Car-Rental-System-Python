# car_rental/models/rental.py

class Rental:
    def __init__(self, id, user_id, car_id, start_date, end_date, return_date, fine):
        self.id = id
        self.user_id = user_id
        self.car_id = car_id
        self.start_date = start_date
        self.end_date = end_date
        self.return_date = return_date
        self.fine = fine