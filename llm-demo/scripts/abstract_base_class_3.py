"""
抽象基类的实际价值：多态 + 接口规范
"""

from abc import ABC, abstractmethod
from typing import List, Dict


# ============================================================
# 1. 定义统一的接口规范
# ============================================================

class BaseLLMClient(ABC):
    """所有 LLM 客户端必须遵守的接口规范"""
    
    @abstractmethod
    def generate(self, prompt: str) -> str:
        """生成文本"""
        pass
    
    @abstractmethod
    def get_model_name(self) -> str:
        """获取模型名称"""
        pass


# ============================================================
# 2. 不同厂商的不同实现（多态）
# ============================================================

class OpenAIClient(BaseLLMClient):
    """OpenAI 实现"""
    
    def generate(self, prompt: str) -> str:
        return f"[OpenAI GPT-4] 回复: {prompt}"
    
    def get_model_name(self) -> str:
        return "GPT-4"


class DeepSeekClient(BaseLLMClient):
    """DeepSeek 实现"""
    
    def generate(self, prompt: str) -> str:
        return f"[DeepSeek] 回复: {prompt}"
    
    def get_model_name(self) -> str:
        return "DeepSeek-V3"


class MockClient(BaseLLMClient):
    """测试用模拟实现"""
    
    def generate(self, prompt: str) -> str:
        return f"[Mock] 模拟回复: {prompt}"
    
    def get_model_name(self) -> str:
        return "Mock-Model"


# ============================================================
# 3. 统一的处理函数（不依赖具体实现）
# ============================================================

def process_prompt(client: BaseLLMClient, prompt: str) -> None:
    """
    统一的处理函数
    
    无论传入的是 OpenAI、DeepSeek 还是 Mock，
    代码都是一样的写法 —— 这就是多态的价值
    """
    print(f"使用模型: {client.get_model_name()}")
    print(f"回复: {client.generate(prompt)}")
    print()


# ============================================================
# 运行示例
# ============================================================

if __name__ == "__main__":
    # 创建不同厂商的客户端
    openai = OpenAIClient()
    deepseek = DeepSeekClient()
    mock = MockClient()
    
    # 用同样的方式处理不同的客户端
    process_prompt(openai, "什么是机器学习？")
    process_prompt(deepseek, "什么是深度学习？")
    process_prompt(mock, "什么是人工智能？")