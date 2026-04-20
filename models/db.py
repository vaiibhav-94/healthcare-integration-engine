from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite database
engine = create_engine("sqlite:///lab.db")

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# Table definition
class LabResult(Base):
    __tablename__ = "lab_results"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String)
    patient_name = Column(String)
    test_name = Column(String)
    result = Column(String)

# Create tables
Base.metadata.create_all(bind=engine)