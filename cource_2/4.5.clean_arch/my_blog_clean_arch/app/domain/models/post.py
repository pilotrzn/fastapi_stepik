from dataclasses import dataclass


@dataclass
class Post:
    title: str
    content: str
    category_id: int

    id: int | None = None  # ID будет None до сохранения
