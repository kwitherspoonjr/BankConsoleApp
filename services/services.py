from typing import List, Optional
from app.models.item import ItemCreate, ItemResponse
from app.repositories.item_repo import ItemRepository

class ItemService:
    def __init__(self, repo: ItemRepository):
        self.repo = repo

    def get_all_items(self) -> List[ItemResponse]:
        items = self.repo.get_all()
        return [ItemResponse(**item) for item in items]

    def get_item_by_id(self, item_id: int) -> Optional[ItemResponse]:
        item = self.repo.get_by_id(item_id)
        if not item:
            return None
        return ItemResponse(**item)

    def create_item(self, item_data: ItemCreate) -> ItemResponse:
        created_item = self.repo.create(item_data)
        return ItemResponse(**created_item)

    def delete_item(self, item_id: int) -> bool:
        return self.repo.delete(item_id)