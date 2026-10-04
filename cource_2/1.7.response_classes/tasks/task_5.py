from fastapi.responses import RedirectResponse, JSONResponse
from fastapi import FastAPI

app = FastAPI()


@app.get("/check/{value}", response_class=JSONResponse)
async def check_value(value: int):
    if value > 10:
        return RedirectResponse(url="/high")
    return {"status": "Low value"}


@app.get("/high", response_class=JSONResponse)
async def high():
    return JSONResponse({"status": "High value"})
