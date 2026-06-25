from src.bll.interfaces import IBusinessLogic
from src.dal.interfaces import IDataAccess


class BusinessLogic(IBusinessLogic):
    # Впровадження залежностей (Dependency Injection) через інтерфейс DAL
    def __init__(self, dal: IDataAccess):
        self.dal = dal

    def process_and_save_data(self, filepath: str):
        raw_data = self.dal.read_from_csv(filepath)

        valid_data = []
        for row in raw_data:
            if int(row['age']) >= 18:
                valid_data.append(row)

        self.dal.save_to_db(valid_data)
        return len(valid_data)