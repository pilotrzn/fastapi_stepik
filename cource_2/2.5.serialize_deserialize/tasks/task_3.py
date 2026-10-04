from pydantic import BaseModel


class Item(BaseModel):
    item_name: str
    price: float


class Order(BaseModel):
    order_id: int
    items: list["Item"]


order_instance = Order(
    order_id=210,
    items=[Item(item_name="Nubuk", price=150000), Item(item_name="pleshka", price=800)],
)

result = order_instance.model_dump_json()

print(result)
