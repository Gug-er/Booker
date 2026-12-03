import json

import pytest
from httpx import ASGITransport, AsyncClient

from src.api.deps.database import DBManager
from src.config import settings
from src.db import Base, async_session_maker_null_pool, engine_null_pool
from src.main import app
from src.models import *
from src.schemas.hotel import HotelAdd
from src.schemas.room import RoomAdd


@pytest.fixture(scope="session", autouse=True)
async def check_env_mode():
    assert settings.MODE == "TEST"


@pytest.fixture()
async def db():
    async with DBManager(session_factory=async_session_maker_null_pool) as db:
        yield db


@pytest.fixture(scope="session", autouse=True)
async def setup_database(check_env_mode):
    async with engine_null_pool.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    with open("tests/mock_hotels.json") as hotels_file:  # noqa ASYNC230
        hotels_json = json.load(hotels_file)
    with open("tests/mock_rooms.json") as rooms_file:  # noqa ASYNC230
        rooms_json = json.load(rooms_file)

    hotels = [HotelAdd.model_validate(hotel_json) for hotel_json in hotels_json]
    rooms = [RoomAdd.model_validate(room_json) for room_json in rooms_json]

    async with DBManager(session_factory=async_session_maker_null_pool) as db_:
        await db_.hotel.add_bulk(hotels)
        await db_.room.add_bulk(rooms)


@pytest.fixture(scope="session", autouse=True)
async def ac(setup_database):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac


@pytest.fixture(scope="session", autouse=True)
async def register_testuser(setup_database, ac):
    await ac.post(
        "/auth/register",
        json={
            "email": "test@user.com",
            "password": "testuserpass",
            "first_name": "Test",
            "last_name": "User",
        },
    )
