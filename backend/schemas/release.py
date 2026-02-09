from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ReleaseCreateFromUPC(BaseModel):
    upc: str = Field(..., min_length=12, max_length=14)
    artist: str | None = None
    title: str | None = None
    release_date: str | None = None
    cover_url: str | None = None

    @field_validator("upc")
    @classmethod
    def validate_upc(cls, value: str) -> str:
        if not value.isdigit():
            raise ValueError("UPC must be numeric")
        return value


class ReleaseOut(BaseModel):
    slug: str
    upc: str
    artist: str
    title: str
    release_date: str
    cover_url: str | None = None
    model_config = ConfigDict(from_attributes=True)


class ReleaseCreateResponse(BaseModel):
    slug: str
    release: ReleaseOut
