from fastapi import FastAPI, Depends

from pyrate_limiter import Duration, Limiter, Rate
from fastapi_limiter.depends import RateLimiter


app = FastAPI()


@app.get(
    "/info",
    dependencies=[Depends(RateLimiter(limiter=Limiter(Rate(5, Duration.MINUTE * 5))))],
)
async def get_info():
    return {"message": "Это защищенная информация."}
