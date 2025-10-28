from models import item


class ItemCreateReq(item.ItemWithPrice):
    pass


class ItemDetailResp(item.ItemWithPrice):
    id: str
