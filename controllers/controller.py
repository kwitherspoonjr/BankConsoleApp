from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from app.models.item import ItemCreate, ItemResponse
from app.repositories.repo import ItemRepository
from app.services.service import ItemService

router = APIRouter(prefix="/items", tags=["Items"])

# Singleton repository instance for mock state persistence
_repo_instance = ItemRepository()

def get_item_service() -> ItemService:
    return ItemService(_repo_instance)

@router.get("/", response_model=List[ItemResponse])
def get_items(service: ItemService = Depends(get_item_service)):
    return service.get_all_items()

@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int, service: ItemService = Depends(get_item_service)):
    item = service.get_item_by_id(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate, service: ItemService = Depends(get_item_service)):
    return service.create_item(item)

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, service: ItemService = Depends(get_item_service)):
    success = service.delete_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item not found")