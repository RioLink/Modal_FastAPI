from pydantic import BaseModel

class ResourceCreate(BaseModel):
    name: str
    type: str
    description: str | None = None

class ResourceOut(BaseModel):
    id: int
    name: str
    type: str

    class Config:
        orm_mode = True