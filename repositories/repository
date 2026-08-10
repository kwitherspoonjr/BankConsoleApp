from typing import List

from models.models import Customer
from data import customers

class Repository:

    def get_all(self) -> List[Customer]:
        return customers

    def get_by_id(self, customer_id: int) -> Customer | None:
        for Customer in customers:
            if customer.id == customer_id:
                return customer
        return None