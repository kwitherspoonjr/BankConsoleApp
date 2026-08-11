from typing import List

from models.models import Customer
from data import customers

class Repository:

    def get_all(self) -> List[Customer]:
        return customers

    def get_by_id(self, customer_id: int) -> Customer | None:
        for Customer in customers:
            if Customer.id == customer_id:
                return Customer
        return None