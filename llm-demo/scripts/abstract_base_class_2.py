from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

class BaseLLMClient(ABC):
    """完整的 LLM 客户端接口"""
    
    @abstractmethod
    def __init__(self, api_key: str, base_url: str, timeout: int = 30):
        """初始化客户端"""
        pass
    
    @abstractmethod
    def generate(
        self,
        prompt: str,
        max_tokens: int = 100,
        temperature: float = 0.7,
        **kwargs
    ) -> str:
        """单轮文本生成"""
        pass
    
    @abstractmethod
    def chat(
        self,
        messages: list[Dict[str, str]],
        max_tokens: int = 100,
        temperature: float = 0.7,
        **kwargs
    ) -> str:
        """多轮对话"""
        pass
    
    @abstractmethod
    def count_tokens(self, text: str) -> int:
        """计算 token 数量"""
        pass
    
    def health_check(self) -> bool:
        """健康检查（可选实现）"""
        return True

class FakeLLMClient(BaseLLMClient):
    """模拟客户端（用于测试）"""
    
    def __init__(self, api_key: str, base_url: str, timeout: int = 30):
        self.api_key = api_key
        self.base_url = base_url
        self.timeout = timeout
    
    def generate(self, prompt: str, max_tokens: int = 100, temperature: float = 0.7, **kwargs) -> str:
        return f"[模拟响应] 你说了: {prompt}"
    
    def chat(self, messages: list[Dict[str, str]], max_tokens: int = 100, temperature: float = 0.7, **kwargs) -> str:
        return f"[模拟对话] 共 {len(messages)} 条消息"
    
    def count_tokens(self, text: str) -> int:
        return len(text) // 2

client = FakeLLMClient("fake-key", "https://fake.com")
print(client.generate("你好"))  # [模拟响应] 你说了: 你好