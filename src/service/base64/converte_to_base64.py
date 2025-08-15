from abc import ABC, abstractmethod

class ConverteToBase64(ABC):

    @abstractmethod
    def to_base64(self, temp_path: str) -> str:
        pass