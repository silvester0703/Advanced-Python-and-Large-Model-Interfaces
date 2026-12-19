class LLMRequest:
    """普通类：需要大量样板代码"""
    def __init__(self, prompt: str, max_tokens: int = 100, temperature: float = 0.7):
        self.prompt = prompt
        self.max_tokens = max_tokens
        self.temperature = temperature
    
    def __repr__(self):
        return f"LLMRequest(prompt={self.prompt!r}, max_tokens={self.max_tokens}, temperature={self.temperature})"
    
    def __eq__(self, other):
        if not isinstance(other, LLMRequest):
            return False
        return (self.prompt == other.prompt and 
                self.max_tokens == other.max_tokens and 
                self.temperature == other.temperature)

req = LLMRequest("hello")
print(req)  # LLMRequest(prompt='hello', max_tokens=100, temperature=0.7)


import dataclasses
from dataclasses import dataclass
from typing import Optional, List

@dataclass
class LLMRequest:
    """数据类：自动生成 __init__、__repr__、__eq__"""
    prompt: str
    max_tokens: int = 100
    temperature: float = 0.7
    top_p: Optional[float] = None
    stop: Optional[List[str]] = None

@dataclass
class LLMResponse:
    """大模型响应数据类"""
    text: str
    tokens_used: int
    finish_reason: str
    model: str

# 使用（简洁！）
req = LLMRequest("hello", max_tokens=200, temperature=0.9)
print(req)  
# LLMRequest(prompt='hello', max_tokens=200, temperature=0.9, top_p=None, stop=None)

# 便捷复制（浅拷贝）
req2 = dataclasses.replace(req, temperature=0.5)
print(req2.temperature)  # 0.5

# 转为字典
from dataclasses import asdict
# asdict 是 dataclasses 模块提供的一个工具函数，用于将 @dataclass 类的实例转换成字典。
print(asdict(req))
# {'prompt': 'hello', 'max_tokens': 200, 'temperature': 0.9, 'top_p': None, 'stop': None}


from dataclasses import dataclass, field
from typing import Optional, List, Dict
from datetime import datetime

@dataclass
class Message:
    """对话消息"""
    role: str  # 'system' | 'user' | 'assistant'
    content: str
    name: Optional[str] = None

@dataclass
class ChatCompletionRequest:
    """对话补全请求"""
    model: str
    messages: List[Message]
    temperature: float = 0.7
    max_tokens: int = 100
    stream: bool = False
    tools: Optional[List[Dict]] = None
    
@dataclass
class ChatCompletionResponse:
    """对话补全响应"""
    id: str
    model: str
    choices: List[Dict]
    usage: Dict[str, int]
    created: int = field(default_factory=lambda: int(datetime.now().timestamp()))
    
    @property
    def content(self) -> str:
        """便捷属性：获取第一条回复内容"""
        if self.choices:
            return self.choices[0].get("message", {}).get("content", "")
        return ""

# 使用
request = ChatCompletionRequest(
    model="gpt-4",
    messages=[
        Message(role="system", content="You are a helpful assistant."),
        Message(role="user", content="Hello!")
    ],
    temperature=0.8
)

print(request)