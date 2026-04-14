
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from dashboard_service import (
    get_dashboard_summary,
    get_allocations_by_du
)

app = FastAPI(title="RMG Dashboard API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/dashboard/summary")
def dashboard_summary(db: Session = Depends(get_db)):
    """
    Main KPI dashboard for PMO/RMG
    """
    return get_dashboard_summary(db)


@app.get("/dashboard/allocations/by-du")
def allocations_by_du(db: Session = Depends(get_db)):
    """
    Allocation count grouped by Delivery Unit
    """
    data = get_allocations_by_du(db)
    return [{"delivery_unit": du, "allocations": count} for du, count in data]
``
