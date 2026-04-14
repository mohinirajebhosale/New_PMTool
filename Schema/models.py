
from sqlalchemy import Column, String, Integer, Boolean, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Requirement(Base):
    __tablename__ = "requirements"

    requirement_id = Column(Integer, primary_key=True)
    status = Column(String)
    delivery_unit = Column(String)

class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True)
    bench_status = Column(Boolean)

class CandidatePipeline(Base):
    __tablename__ = "candidate_pipeline"

    pipeline_id = Column(Integer, primary_key=True)
    pipeline_status = Column(String)

class ApprovalRequest(Base):
    __tablename__ = "approval_requests"

    approval_id = Column(Integer, primary_key=True)
    status = Column(String)

class Allocation(Base):
    __tablename__ = "allocations"

    allocation_id = Column(Integer, primary_key=True)
    requirement_id = Column(Integer)
    employee_id = Column(Integer)
