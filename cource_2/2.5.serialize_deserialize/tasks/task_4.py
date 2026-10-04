from pydantic import BaseModel, EmailStr, SecretStr


class User(BaseModel):
    name: str
    email: EmailStr
    password: SecretStr


user_instance = User(name="Alex", email="www@mail.ru", password="qwe1234qwe")

result = user_instance.model_dump_json(exclude={"password"})
print(result)
