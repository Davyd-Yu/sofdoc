from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class InsurancePolicyModel(Base):
    __tablename__ = 'insurance_policies'
    id = Column(Integer, primary_key=True, autoincrement=True)
    client_name = Column(String)
    age = Column(Integer)
    country = Column(String)
    health_status = Column(String)
    base_price = Column(Float)