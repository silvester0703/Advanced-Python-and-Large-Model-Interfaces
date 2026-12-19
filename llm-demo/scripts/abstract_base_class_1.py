from abc import ABC, abstractmethod

class BaseLLMClient(ABC):
    """抽象基类：定义所有 LLM 客户端的统一接口"""
    
    @abstractmethod
    def generate(self, prompt: str) -> str:
        """生成文本（必须实现）"""
        pass
    
    @abstractmethod
    def chat(self, messages: list[dict]) -> str:
        """多轮对话（必须实现）"""
        pass
    
    def get_model_name(self) -> str:
        """具体方法：子类可以直接使用"""
        return "unknown"

# 无法实例化抽象类
# client = BaseLLMClient()  # ❌ TypeError

class OpenAIClient(BaseLLMClient):
    def generate(self, prompt: str) -> str:
        return f"OpenAI: {prompt}"
    
    def chat(self, messages: list[dict]) -> str:
        return f"OpenAI 对话: {len(messages)} 条消息"

# 可以实例化（所有抽象方法都已实现）
client = OpenAIClient()
print(client.generate("你好"))  # OpenAI: 你好
print(client.chat([{1:'第一条对话'},{2:'第2条对话'}]))  # OpenAI 对话: 2 条消息