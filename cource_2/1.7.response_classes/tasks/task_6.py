from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/user/{name}", response_class=HTMLResponse)
async def hello_user(name: str):
    return HTMLResponse(f"<h1>Hello, {name}!</h1>")
