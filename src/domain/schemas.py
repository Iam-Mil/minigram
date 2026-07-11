from pydantic import BaseModel


class UserSchema(BaseModel):
    id: int
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    is_online: bool


class MessageSchema(BaseModel):
    text: str
    is_outgoing: bool


class OutMessageSchema(BaseModel):
    text: str
    to_user: UserSchema
