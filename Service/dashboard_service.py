from sqlalchemy.orm import Session
from models import Requirement, Employee, CandidatePipeline, ApprovalRequest, Allocation
from sqlalchemy import func

def get_dashboard_summary(db: Session):
    return {
        "requirements": {
            "open": db.query(Requirement).filter(Requirement.status == "OPEN").count(),
            "fulfilled": db.query(Requirement).filter(Requirement.status == "FULFILLED").count()
        },
        "resources": {
            "bench": db.query(Employee).filter(Employee.bench_status == True).count(),
            "allocated": db.query(Employee).filter(Employee.bench_status == False).count()
        },
        "pipeline": {
            "in_pipeline": db.query(CandidatePipeline)
                .filter(CandidatePipeline.pipeline_status == "IN_PIPELINE").count(),
            "allocated": db.query(CandidatePipeline)
                .filter(CandidatePipeline.pipeline_status == "ALLOCATED").count()
        },
        "approvals": {
            "pending": db.query(ApprovalRequest)
                .filter(ApprovalRequest.status == "AWAITING").count()
        }
    }


def get_allocations_by_du(db: Session):
    return db.query(
        Requirement.delivery_unit,
        func.count(Allocation.allocation_id)
    ).join(
        Allocation,
        Allocation.requirement_id == Requirement.requirement_id
    ).group_by(
        Requirement.delivery_unit
    ).all()
