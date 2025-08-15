from src.service.completion.text import Text
from src.service.completion.vision import Vision

class CompletionFactory:

    @staticmethod
    def create_completion(completion_type: str):
        if completion_type == "text":
            return Text()
        elif completion_type == "vision":
            return Vision()
        else:
            raise ValueError(f"Unknown completion type: {completion_type}")
