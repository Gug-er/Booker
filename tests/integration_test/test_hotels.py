from src.schemas.hotel import HotelAdd
from src.api.deps.database import DBDep



async def test_add_hotel(db):
    hotel_data = HotelAdd(name="Hotel", location="Location", description="Hotel description")
    new_hotel_data = await db.hotel.add(hotel_data)
    await db.commit()

    assert new_hotel_data


async def test_get_hotels(db):
    hotel_data = await db.hotel.get_all()

    assert hotel_data


async def test_delete_hotel(db):
    hotel_delete = await db.hotel.delete(hotel_id=4)

    hotel = await db.hotel.get_filtered(hotel_id=4)

    assert hotel == []