from pydantic import BaseModel, ConfigDict, Field


class StallCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=2)
    owner: str = Field(min_length=2)
    location: str = Field(min_length=2)