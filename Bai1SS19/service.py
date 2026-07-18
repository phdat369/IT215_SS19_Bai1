from fastapi import HTTPException
from model import Warehouse, Package, Waybill


def create_warehouse(db, warehouse_data):
    try:

        warehouse = Warehouse(**warehouse_data.model_dump())

        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)

        return warehouse

    except Exception:
        db.rollback()
        raise HTTPException(500, "SYSTEM_ERROR")
    
def get_warehouse(db, warehouse_id):

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if warehouse is None:
        raise HTTPException(404, "WAREHOUSE_NOT_FOUND")

    return warehouse
def update_package(db, package_id, package_data):

    package = db.query(Package).filter(
        Package.id == package_id
    ).first()

    if package is None:
        raise HTTPException(404, "PACKAGE_NOT_FOUND")

    try:

        update_data = package_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(package, key, value)

        db.commit()
        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise HTTPException(500, "SYSTEM_ERROR")
    
def delete_waybill(db, waybill_id):

    waybill = db.query(Waybill).filter(
        Waybill.id == waybill_id
    ).first()

    if waybill is None:
        raise HTTPException(404, "WAYBILL_NOT_FOUND")

    try:

        db.delete(waybill)
        db.commit()

        return {
            "message": "DELETE_SUCCESS"
        }

    except Exception:
        db.rollback()
        raise HTTPException(500, "SYSTEM_ERROR")
    
