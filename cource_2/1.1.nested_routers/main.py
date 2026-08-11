from fastapi import FastAPI, APIRouter


app = FastAPI()


# Router для блогов
blog_router = APIRouter(prefix="/blogs", tags=["blogs"])


@blog_router.get("/")
async def list_blogs():
    return [
        {"blog_id": 1, "title": "My Tech Blog"},
        {"blog_id": 2, "title": "Travel Blog"},
    ]


@blog_router.get("/{blog_id}")
async def get_blog(blog_id: int):
    return {"blog_id": blog_id, "title": f"Blog {blog_id}"}


# Router для постов (вложен в блоги)
post_router = APIRouter(prefix="/{blog_id}/posts", tags=["posts"])


@post_router.get("/")
async def list_posts(blog_id: int):
    return [
        {"post_id": 1, "blog_id": blog_id, "title": "Post 1"},
        {"post_id": 2, "blog_id": blog_id, "title": "Post 2"},
    ]


@post_router.get("/{post_id}")
async def get_post(blog_id: int, post_id: int):
    return {"post_id": post_id, "blog_id": blog_id, "title": f"Post {post_id}"}


# Включаем post_router в blog_router
blog_router.include_router(post_router)

# Включаем blog_router в приложение
app.include_router(blog_router)
