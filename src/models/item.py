import uuid
from enum import StrEnum

import pydantic


class ItemCategory(StrEnum):
    TOOLS = "tools"
    CONSUMABLES = "consumables"


class ItemCore(pydantic.BaseModel):
    name: str
    description: str
    category: ItemCategory


class ItemWithPrice(ItemCore):
    price: float


class ItemDB(ItemWithPrice):
    id: str | None = pydantic.Field(default_factory=lambda: uuid.uuid4().hex)
