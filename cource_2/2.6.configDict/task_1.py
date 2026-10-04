from pydantic import BaseModel, ConfigDict, EmailStr


class UserInput(BaseModel):
    model_config = ConfigDict(
        from_attributes=True, str_strip_whitespace=True, extra="forbid"
    )
    username: str
    email: EmailStr
