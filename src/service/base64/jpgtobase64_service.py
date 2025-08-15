from src.service.base64.converte_to_base64 import ConverteToBase64
import base64

class JpgToBase64(ConverteToBase64):

    def to_base64(self, temp_path: str) -> str:
        with open(temp_path, "rb") as jpg_file:
            jpg_content = jpg_file.read()
            return base64.b64encode(jpg_content).decode("utf-8")
