from pydantic import BaseModel, Field


class Product(BaseModel):
    product_name: str = Field(alias="name")
    product_price: float = Field(alias="price")


product_instance = Product(name="Mobilo", price=15000)

result = product_instance.model_dump(by_alias=True)

print(result)
