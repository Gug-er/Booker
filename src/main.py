import uvicorn
from fastapi import FastAPI
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

from contextlib import asynccontextmanager
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from src.setup import redis_connector
from src.api.v1.auth import router as auth_router
from src.api.v1.hotel import router as hotel_router
from src.api.v1.room import router as room_router
from src.api.v1.facility import router as facility_router
from src.api.v1.booking import router as booking_router



@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_connector.connect() 

    FastAPICache.init(RedisBackend(redis_connector.redis), prefix="fastapi-cache")

    yield
    await redis_connector.close()


app = FastAPI(lifespan=lifespan)

app.include_router(auth_router)
app.include_router(hotel_router)
app.include_router(room_router)
app.include_router(booking_router)
app.include_router(facility_router)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)