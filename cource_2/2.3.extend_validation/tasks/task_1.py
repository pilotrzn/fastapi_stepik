from pydantic import BaseModel, field_validator


class Item(BaseModel):
    item_name: str
    price: float

    @field_validator("price")
    @classmethod
    def validate_price(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("Price must be positive")
        if value > 1000:
            raise ValueError("Price must not exceed 1000")
        return value


class User(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        # Проверяем, что строка не пустая и не состоит только из пробелов
        if not value or not all(c.isalpha() or c.isspace() for c in value):
            raise ValueError("Name must contain only letters and spaces")
        return value
