class HttpClient:
    """HTTP 客户端"""
    def post(self, url: str, data: dict) -> dict:
        print(f"POST {url}")
        return {"status": 200, "data": data}

class LLMClient:
    """组合模式：LLM 客户端包含 HTTP 客户端"""
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.http = HttpClient()  # 组合
    
    def generate(self, prompt: str) -> str:
        response = self.http.post("https://api.llm.com/v1/generate", {"prompt": prompt})
        return response["data"]

client = LLMClient("sk-xxx")
print(client.generate("你好"))