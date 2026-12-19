# 父类（基类）
class LLMClient:
    """大模型客户端基类"""
    
    def __init__(self, api_key: str, base_url: str):
        self.api_key = api_key
        self.base_url = base_url
    
    def generate(self, prompt: str) -> str:
        """生成响应（子类必须重写）"""
        raise NotImplementedError("子类必须实现 generate 方法")

# 子类（派生类）
class OpenAIClient(LLMClient):
    """OpenAI 客户端"""
    
    def generate(self, prompt: str) -> str:
        # 使用 OpenAI 特定 API
        return f"OpenAI 响应: {prompt}"

class QwenClient(LLMClient):
    """通义千问客户端"""
    
    def generate(self, prompt: str) -> str:
        # 使用通义千问特定 API
        return f"通义千问响应: {prompt}"

# 使用
client = OpenAIClient(api_key="sk-xxx", base_url="https://api.openai.com")
response = client.generate("你好")
print(response)  # OpenAI 响应: 你好

client2 = QwenClient(api_key="sk-xxx", base_url="https://www.qianwen.com/")
response2 = client2.generate("忙，都忙")
print(response2) 





class BaseLLMClient:
    def __init__(self,api_key:str,base_url:str, timeout:int=30) -> None:
        self.api_key = api_key
        self.base_url = base_url
        self.timeout = timeout
        self._request_count = 0

    def _log_request(self,prompt:str):
        '''记录次数'''
        self._request_count += 1
        print(f'第 {self._request_count} 次请求 ，发送了 :{prompt[:20]}...')

class OpenAIClient2(BaseLLMClient):
    def __init__(self, api_key: str, base_url: str, timeout: int = 30, model:str='gpt-4') -> None:
        # 从父类拿哪些属性过来
        super().__init__(api_key, base_url, timeout)
        # 子类特有的属性
        self.model = model

    def generate(self,prompt:str):
        # 调用父类方法
        self._log_request(prompt)
        # 后续还会有 发送请求得到响应甚至解析内容，略
        return f'{self.model}响应了:{prompt}'

client_openai = OpenAIClient2(api_key='sk-xxx',base_url='https://api.openai.com')

res = client_openai.generate('今天中午吃什么？')
print(res)

res2 = client_openai.generate('今天晚上吃什么？')
print(res2)

res3 = client_openai.generate('今天夜宵吃什么？')
print(res3)

#方法重写
class BaseLLMClient:
    def generate(self, prompt: str) -> str:
        return f"通用响应: {prompt}"

class SpecialClient(BaseLLMClient):
    def generate(self, prompt: str) -> str:
        # 完全重写，不调用父类
        return f"⭐ 特殊处理: {prompt.upper()} ⭐"

client = SpecialClient()
print(client.generate("hello"))  # ⭐ 特殊处理: HELLO ⭐



# 多重继承
class LoggingMixin:
    """日志混入类（Mixin）"""
    def log(self, message: str):
        print(f"[LOG] {message}")

class TimeoutMixin:
    """超时混入类"""
    def set_timeout(self, seconds: int):
        self.timeout = seconds

class OpenAIClient4(BaseLLMClient, LoggingMixin, TimeoutMixin):
    def generate(self, prompt: str) -> str:
        self.log("开始生成")
        return f"响应: {prompt}"
# 方法解析顺序（MRO）
print(OpenAIClient4.__mro__)
# (<class '__main__.OpenAIClient'>, <class '__main__.BaseLLMClient'>, 
#  <class '__main__.LoggingMixin'>, <class '__main__.TimeoutMixin'>, <class 'object'>)
client = OpenAIClient4()
client.set_timeout(3)
print(client.timeout)
print(client.generate('他好不好'))
#3
#[LOG] 开始生成
#响应: 他好不好