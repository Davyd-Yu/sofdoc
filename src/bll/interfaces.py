from abc import ABC, abstractmethod

class IBusinessLogic(ABC):
    @abstractmethod
    def process_and_save_data(self, filepath: str):
        pass