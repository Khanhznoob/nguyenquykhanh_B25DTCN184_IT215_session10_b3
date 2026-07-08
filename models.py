from database import base
from sqlalchemy import Column, String, Integer

class InventoryModel(base):
    __tablename__ = "inventories"
    id = Column(Integer, primary_key=True)
    warehouse_code = Column(String(50), unique=True, nullable=False)
    location = Column(String(100), nullable=False)