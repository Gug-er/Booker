from src.models.user import UserModel
from src.repos.mappers.base import DataMapper
from src.schemas.user import UserHashedPassword, UserSchema


class UserDataMapper(DataMapper):
    db_model = UserModel
    schema = UserSchema


class UserHashedPasswordDataMapper(DataMapper):
    db_model = UserModel
    schema = UserHashedPassword
