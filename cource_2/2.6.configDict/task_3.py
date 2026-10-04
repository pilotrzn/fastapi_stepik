from pydantic import BaseModel, Field, ConfigDict


class UserPayload(BaseModel):
    full_name: str = Field(..., alias="fullName")
    age: float

    model_config = ConfigDict(populate_by_name=True)
