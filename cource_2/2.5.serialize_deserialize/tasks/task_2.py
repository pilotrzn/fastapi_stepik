from pydantic import BaseModel


class Profile(BaseModel):
    bio: str
    age: int


class User(BaseModel):
    name: str
    profile: Profile


user_instance = User(name="Alex", profile=Profile(bio="piypiy", age=30))

result = user_instance.model_dump()

print(result)
