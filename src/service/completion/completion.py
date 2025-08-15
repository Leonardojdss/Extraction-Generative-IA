from abc import ABC, abstractmethod

class Completion(ABC):

    @abstractmethod
    def completion(self, prompt: str) -> str:
        pass