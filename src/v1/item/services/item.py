from models import item
from repository.item import ItemRepository
from v1.item.models.item import ItemCreateReq, ItemDetailResp


async def get_item(item_id: str, item_repository: ItemRepository) -> ItemDetailResp | None:
    raw_item = await item_repository.fetch(item_id)
    if raw_item is None:
        return None
    return ItemDetailResp(**raw_item)


async def create_item(
    item_create_req: ItemCreateReq,
    item_repository: ItemRepository,
) -> ItemDetailResp | None:
    item_db = item.ItemDB(**item_create_req.model_dump())
    created_item = await item_repository.create(item_db.model_dump())
    if created_item is None:
        return None

    return ItemDetailResp(**created_item)


async def get_all_items(item_repository: ItemRepository) -> list[ItemDetailResp] | None:
    raw_items = await item_repository.get_all()
    if raw_items is None:
        return None
    return [ItemDetailResp(**item) for item in raw_items]
