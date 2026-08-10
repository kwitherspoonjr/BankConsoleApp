from pydantic import BaseModel

class Customer(BaseModel):
    customer_id: str
    name: str
    accounts: list = []

    def add_account(self, account):
        self.accounts.append(account)