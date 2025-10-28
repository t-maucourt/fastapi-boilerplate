import fastapi
from services import item as item_services

from repository.item import ItemRepository

from .models import item

router = fastapi.APIRouter(prefix="/item")


@router.get("/{item_id}")
async def get_item(item_id: str, item_repository: ItemRepository) -> item.ItemDetailResp | None:
    return await item_services.get_item(item_id, item_repository)


@router.get("/")
async def get_all_items(item_repository: ItemRepository) -> list[item.ItemDetailResp] | None:
    return await item_services.get_all_items(item_repository)


@router.post("/")
async def create_item(
    item_create_req: item.ItemCreateReq,
    item_repository: ItemRepository,
) -> item.ItemDetailResp | None:
    return await item_services.create_item(item_create_req, item_repository)
