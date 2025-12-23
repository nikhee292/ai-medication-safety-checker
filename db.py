from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

DB_URL = "sqlite:///med_safety.db"

engine = create_engine(DB_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()

class Interaction(Base):
    __tablename__ = "interactions"
    id = Column(Integer, primary_key=True)
    drug_a = Column(String(120), nullable=False)
    drug_b = Column(String(120), nullable=False)
    severity = Column(String(20), nullable=False)  # Low / Medium / High
    note = Column(Text, nullable=False)

class CheckLog(Base):
    __tablename__ = "check_logs"
    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    age = Column(Integer, nullable=True)
    conditions = Column(Text, nullable=True)  # comma-separated
    meds = Column(Text, nullable=False)       # comma-separated
    findings = Column(Text, nullable=True)    # summary text

def init_db():
    Base.metadata.create_all(bind=engine)
