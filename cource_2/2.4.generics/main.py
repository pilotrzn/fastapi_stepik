from typing import TypeVar, Generic

from pydantic import BaseModel, ValidationError


T = TypeVar("T")  # Определяем переменную типа T


class ApiResponse(BaseModel, Generic[T]):
    status: str
    message: str
    data: T


# ApiResponse со строкой в data:
string_response = ApiResponse[str](
    status="success", message="String returned", data="Hello, world!"
)
print(string_response)

# ApiResponse с числом (int) в data:
int_response = ApiResponse[int](status="success", message="Integer returned", data=123)
print(int_response)
