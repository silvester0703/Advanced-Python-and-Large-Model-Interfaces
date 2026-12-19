from abc import ABC, abstractmethod
from typing import List, Dict, Optional

class BaseLLMClient(ABC):
    """所有 LLM 客户端必须实现的接口"""
    
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """单轮文本生成"""
        pass
    
    @abstractmethod
    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """多轮对话"""
        pass
    
    @abstractmethod
    def count_tokens(self, text: str) -> int:
        """计算 token 数量"""
        pass


    