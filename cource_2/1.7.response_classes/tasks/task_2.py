from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

app = FastAPI()


@app.get("/status", response_class=PlainTextResponse)
async def get_status():
    return PlainTextResponse("API is running", status_code=200)
