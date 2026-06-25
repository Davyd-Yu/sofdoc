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