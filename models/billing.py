# car_rental/models/billing.py

class Billing:
    def __init__(self, id, rental_id, base_amount, fine, tax, total):
        self.id = id
        self.rental_id = rental_id
        self.base_amount = base_amount
        self.fine = fine
        self.tax = tax
        self.total = total