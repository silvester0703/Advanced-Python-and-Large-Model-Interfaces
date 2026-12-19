from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Dict, Optional
import random
import time
from functools import wraps

# 1. 异常体系
class LLMError(Exception): pass
class RateLimitError(LLMError): pass
class TimeoutError(LLMError): pass
class AuthError(LLMError): pass

# 2. 抽象接口
class BaseLLMClient(ABC):
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        pass
    
    @abstractmethod
    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        pass

# 3. 装饰器
def retry(max_attempts=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except (RateLimitError, TimeoutError) as e:
                    if attempt == max_attempts:
                        raise
                    print(f"[重试 {attempt}/{max_attempts}] {e}")
                    time.sleep(0.5 * attempt)
            return None
        return wrapper
    return decorator

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"[计时] {func.__name__} 耗时 {time.time() - start:.2f}s")
        return result
    return wrapper

# 4. Fake Model
@dataclass
class FakeLLMClient(BaseLLMClient):
    fixed_response: str = "模拟响应"
    delay: float = 0.0
    fail_rate: float = 0.0
    timeout_rate: float = 0.0
    rate_limit_rate: float = 0.0
    _total_tokens: int = field(default=0, init=False)
    
    @retry(max_attempts=3)
    @timer
    def generate(self, prompt: str, **kwargs) -> str:
        if self.delay > 0:
            time.sleep(self.delay)
        
        if random.random() < self.timeout_rate:
            raise TimeoutError("请求超时")
        
        if random.random() < self.rate_limit_rate:
            raise RateLimitError("触发限流")
        
        if random.random() < self.fail_rate:
            raise LLMError("随机生成失败")
        
        response = f"{self.fixed_response}: {prompt[:20]}..."
        self._total_tokens += len(prompt) // 2 + len(response) // 2
        return response
    
    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        prompt = " ".join([m["content"] for m in messages])
        return self.generate(prompt, **kwargs)
    
    def get_usage(self) -> dict:
        return {"total_tokens": self._total_tokens}

# 5. 使用
if __name__ == "__main__":
    client = FakeLLMClient(
        fixed_response="你好！",
        delay=0.1,
        fail_rate=0.3
    )
    
    for i in range(5):
        try:
            result = client.generate(f"第{i+1}次测试")
            print(f"结果: {result}")
        except Exception as e:
            print(f"最终失败: {e}")