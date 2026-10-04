from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()


@app.get("/go-home")
async def old_path():
    return RedirectResponse(url="/home", status_code=302)


@app.get("/home")
async def new_path():
    return {"page": "Home"}
