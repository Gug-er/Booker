from src.models.facility import FacilityModel, RoomFacilityModel
from src.repos.mappers.base import DataMapper
from src.schemas.facility import FacilitySchema, RoomFacilitySchema


class FacilityDataMapper(DataMapper):
    db_model = FacilityModel
    schema = FacilitySchema


class RoomFacilityDataMapper(DataMapper):
    db_model = RoomFacilityModel
    schema = RoomFacilitySchema
