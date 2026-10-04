from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()


@app.get("/hello", response_class=JSONResponse)
async def get_hello():
    content = {"message": "Hello, API!"}
    headers = {"X-Api-Version": "1.0"}
    return JSONResponse(content=content, headers=headers)
