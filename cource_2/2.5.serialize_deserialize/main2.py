from datetime import date, datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel


class UserRole(str, Enum):
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"


class UserProfile(BaseModel):
    id: UUID
    name: str
    email: str
    created_at: datetime
    birth_date: date
    role: UserRole


user_instance = UserProfile(
    id=uuid4(),
    name="Alice Johnson",
    email="alice@example.com",
    created_at=datetime.now(tz=timezone.utc),
    birth_date=date(1990, 5, 15),
    role=UserRole.EDITOR,
)

# Экспорт в словарь (поведение по умолчанию, equivalent to mode='python')
default_dump_dict = user_instance.model_dump()
print("Словарь (поведение по умолчанию):")
print(default_dump_dict)
# Пример вывода: {'id': UUID('...'), 'name': 'Alice Johnson', 'email': 'alice@example.com', 'created_at': datetime.datetime(...), 'birth_date': datetime.date(...), 'role': <UserRole.EDITOR: 'editor'>}
print(
    f"Тип created_at в словаре: {type(default_dump_dict['created_at'])}"
)  # <class 'datetime.datetime'>
print(f"Тип id в словаре: {type(default_dump_dict['id'])}")  # <class 'uuid.UUID'>


# user_instance определен ранее

# Экспорт в JSON-строку без форматирования
compact_json = user_instance.model_dump_json()
print("\nКомпактный JSON:")
print(compact_json)

# Экспорт в JSON-строку с форматированием
pretty_json = user_instance.model_dump_json(indent=2)
print("\nОтформатированный JSON:")
print(pretty_json)
