from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schema import *
from service import *

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/warehouses", status_code=201)
def create(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return create_warehouse(db, warehouse)


@app.get(
    "/warehouses/{warehouse_id}",
    response_model=WarehouseDetailResponse
)
def detail(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    return get_warehouse(db, warehouse_id)


@app.patch("/packages/{package_id}")
def update(
    package_id: int,
    package: PackageUpdate,
    db: Session = Depends(get_db)
):
    return update_package(db, package_id, package)


@app.delete("/waybills/{waybill_id}")
def delete(
    waybill_id: int,
    db: Session = Depends(get_db)
):
    return delete_waybill(db, waybill_id)