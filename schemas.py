from pydantic import BaseModel

class InventoryCreate(BaseModel):
    warehouse_code: str
    location: str

class InventoryRespont(BaseModel):
    id : int
    warehouse_code: str
    location: str