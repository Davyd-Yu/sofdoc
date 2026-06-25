from abc import ABC, abstractmethod

class IPresentation(ABC):
    @abstractmethod
    def display_status(self, message: str):
        pass