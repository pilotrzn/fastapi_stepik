from pydantic import BaseModel


class User(BaseModel):
    name: str
    age: int


user_instance = User(name="Alex", age=40)


result = user_instance.model_dump()

print(result)
