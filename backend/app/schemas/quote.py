from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class QuoteCreate(BaseModel):
    content: str = Field(min_length=3, max_length=500)
    anime_id: int
    character_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )
    episode_number: int | None = Field(default=None,gt=0)


class QuoteResponse(BaseModel):
    id: int
    content: str
    user_id: int
    anime_id: int
    character_name: str | None
    episode_number: int | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)