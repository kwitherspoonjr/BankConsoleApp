from typing import List, Optional
from app.models.item import ItemCreate, ItemResponse

class ItemRepository:
    def __init__(self):
        # Hardcoded sample data
        self._db: dict[int, dict] = {
            1: {"id": 1, "name": "Laptop", "price": 999.99, "description": "High-end laptop"},
            2: {"id": 2, "name": "Mouse", "price": 25.50, "description": "Wireless mouse"}
        }
        self._counter = 2

    def get_all(self) -> List[dict]:
        return list(self._db.values())

    def get_by_id(self, item_id: int) -> Optional[dict]:
        return self._db.get(item_id)

    def create(self, item_data: ItemCreate) -> dict:
        self._counter += 1
        new_item = {"id": self._counter, **item_data.model_dump()}
        self._db[self._counter] = new_item
        return new_item

    def delete(self, item_id: int) -> bool:
        if item_id in self._db:
            del self._db[item_id]
            return True
        return False