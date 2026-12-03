from pydantic import BaseModel, ConfigDict

from src.schemas.facility import FacilitySchema


class RoomSchema(BaseModel):
    room_id: int
    hotel_id: int
    title: str
    description: str | None = None
    price: int
    quantity: int

    model_config = ConfigDict(from_attributes=True)


class RoomWithRels(RoomSchema):
    facilities: list[FacilitySchema]


class RoomPatch(BaseModel):
    room_id: int
    hotel_id: int
    title: str | None = None
    description: str | None = None
    price: int | None = None
    quantity: int | None = None


class RoomRequestPatch(BaseModel):
    title: str | None = None
    description: str | None = None
    price: int | None = None
    quantity: int | None = None
    facility_ids: list[int] = []


class RoomAdd(BaseModel):
    hotel_id: int
    title: str
    description: str | None = None
    price: int
    quantity: int


class RoomRequestAdd(BaseModel):
    title: str
    description: str | None = None
    price: int
    quantity: int
    facility_ids: list[int] = []
