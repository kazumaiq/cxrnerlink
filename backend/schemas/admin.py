from pydantic import BaseModel


class AdminStats(BaseModel):
    releases: int
    presaves: int
    unique_users: int
