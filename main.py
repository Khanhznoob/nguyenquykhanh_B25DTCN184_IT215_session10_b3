from database import *
from models import *
from schemas import *
from UserService import *

from fastapi import FastAPI,HTTPException,status,Depends
from sqlalchemy.orm import Session

base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/inventories",response_model=InventoryRespont,status_code=status.HTTP_201_CREATED)
def add_inventory(inventory: InventoryCreate, db: Session=Depends(get_db)):
    check=create_inventory(inventory,db)
    if check == 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )
    return check