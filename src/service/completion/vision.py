from src.service.completion.completion import Completion
from src.infrastructure.connection_openai import ConnectionOpenAI

class Vision(Completion):

    def completion(self, prompt: str, base64: str) -> str:
        client = ConnectionOpenAI.client()
        response = client.chat.completions.create(
            model="gpt-4.1",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64}"
                            }
                        }
                    ]
                }
            ]
        )
        return response.choices[0].message.content
