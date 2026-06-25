import csv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.dal.interfaces import IDataAccess
from src.dal.models import Base, InsurancePolicyModel

class DataAccessORM(IDataAccess):
    def __init__(self, db_url="sqlite:///insurance.db"):
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def read_from_csv(self, filepath: str) -> list:
        data = []
        with open(filepath, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
        return data

    def save_to_db(self, data: list):
        session = self.Session()
        for item in data:
            policy = InsurancePolicyModel(
                client_name=item['client_name'],
                age=int(item['age']),
                country=item['country'],
                health_status=item['health_status'],
                base_price=float(item['base_price'])
            )
            session.add(policy)
        session.commit()
        session.close()

    def get_all(self):
        session = self.Session()
        data = session.query(InsurancePolicyModel).all()
        session.close()
        return data

    def get_by_id(self, policy_id: int):
        session = self.Session()
        policy = session.query(InsurancePolicyModel).filter_by(id=policy_id).first()
        session.close()
        return policy

    def add_policy(self, data: dict):
        session = self.Session()
        new_policy = InsurancePolicyModel(**data)
        session.add(new_policy)
        session.commit()
        session.close()

    def update_policy(self, policy_id: int, data: dict):
        session = self.Session()
        policy = session.query(InsurancePolicyModel).filter_by(id=policy_id).first()
        if policy:
            for key, value in data.items():
                setattr(policy, key, value)
            session.commit()
        session.close()

    def delete_policy(self, policy_id: int):
        session = self.Session()
        policy = session.query(InsurancePolicyModel).filter_by(id=policy_id).first()
        if policy:
            session.delete(policy)
            session.commit()
        session.close()