from pydantic import BaseModel
from typing import Optional

class PropertyBase(BaseModel):
    title: str
    description: str
    city: str
    transaction_type: str
    property_type: str
    price: int
    image_url: str

class PropertyCreate(PropertyBase):
    pass

class Property(PropertyBase):
    id: int

    class Config:
        orm_mode = True
        from_attributes = True
