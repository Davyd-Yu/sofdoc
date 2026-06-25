from abc import ABC, abstractmethod

class IDataAccess(ABC):
    @abstractmethod
    def read_from_csv(self, filepath: str) -> list:
        pass

    @abstractmethod
    def save_to_db(self, data: list):
        pass