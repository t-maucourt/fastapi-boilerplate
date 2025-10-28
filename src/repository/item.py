import abc
import typing
import uuid

from utils.annotation import OptionalDict, OptionalListDict


class ItemRepositoryInterface(abc.ABC):
    @abc.abstractmethod
    async def fetch(self, item_id: str) -> OptionalDict:
        pass

    @abc.abstractmethod
    async def create(self, item: dict) -> OptionalDict:
        pass

    @abc.abstractmethod
    async def get_all(self) -> OptionalListDict:
        pass


class ItemRepositoryX(ItemRepositoryInterface):
    async def fetch(self, item_id: str) -> OptionalDict:
        # fetch object operation here ...
        return {
            "id": item_id,
            "name": "drill",
            "description": "A good ol' drill",
            "category": "tools",
            "price": "42.42",
        }

    async def create(self, item: dict) -> OptionalDict:
        # create object operation here
        return {"id": uuid.uuid4().hex, **item}

    async def get_all(self) -> OptionalListDict:
        # fetch all objects operation
        return [
            {
                "id": uuid.uuid4().hex,
                "name": "drill",
                "description": "A good ol' drill",
                "category": "tools",
                "price": "42.42",
            },
            {
                "id": uuid.uuid4().hex,
                "name": "nails",
                "description": "Something needing hammering",
                "category": "consumable",
                "price": "5.99",
            },
        ]


def get_repository() -> ItemRepositoryInterface:
    return ItemRepositoryX()


ItemRepository = typing.Annotated[ItemRepositoryInterface, get_repository]
