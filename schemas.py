from pydantic import BaseModel


class CreateItemResponse(BaseModel):
    id: int


class CreateItemRequest(BaseModel):
    name: str
    description: str
    weight: float


class UpdateItemRequest(BaseModel):
    name: str
    description: str
    weight: float
