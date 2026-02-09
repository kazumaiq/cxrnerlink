from pydantic import BaseModel, Field


class PresaveRequest(BaseModel):
    telegram_user_id: int = Field(..., ge=1)


class PresaveResponse(BaseModel):
    message: str
    count: int
