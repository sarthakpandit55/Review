from pydantic import BaseModel, Field
from typing import Optional

class CreateProduct(BaseModel):
    id : int
    name : str
    description : Optional[str]
    price : float = Field(..., gt=0)
    stock : int = Field(ge=0)
    categories : str


class UpdateProduct(BaseModel):
    name : Optional[str]
    description : Optional[str]
    price : Optional[float]
    stock : Optional[int]
    categories : Optional[str]

class ProductResponse(CreateProduct):
    id : int