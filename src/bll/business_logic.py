from src.bll.interfaces import IBusinessLogic
from src.dal.interfaces import IDataAccess


class BusinessLogic(IBusinessLogic):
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

    def get_all_policies(self):
        return self.dal.get_all()

    def get_policy(self, policy_id: int):
        return self.dal.get_by_id(policy_id)

    def create_policy(self, data: dict):
        if float(data['base_price']) > 0 and int(data['age']) >= 18:
            self.dal.add_policy(data)

    def edit_policy(self, policy_id: int, data: dict):
        self.dal.update_policy(policy_id, data)

    def remove_policy(self, policy_id: int):
        self.dal.delete_policy(policy_id)