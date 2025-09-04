import cohere
from core.config import settings

class CohereClient:
    _client = None

    @classmethod
    def client(cls) -> cohere.Client:
        if cls._client is None:
            if not settings.COHERE_API_KEY:
                raise RuntimeError("COHERE_API_KEY missing in environment")
            cls._client = cohere.Client(settings.COHERE_API_KEY)
        return cls._client

    @classmethod
    def generate(cls, prompt: str, max_tokens: int = 300) -> str:
        co = cls.client()
        resp = co.generate(model="command-r-plus", prompt=prompt, max_tokens=max_tokens)
        return resp.generations[0].text.strip()
