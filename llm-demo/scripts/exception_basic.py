"""
2.3.1 异常基础回顾
"""

# ============================================================
# 1. 定义异常类型
# ============================================================

class RateLimitError(Exception):
    pass

class TimeoutError(Exception):
    pass


# ============================================================
# 2. 模拟客户端
# ============================================================

class MockClient:
    def generate(self, prompt):
        import random
        rand = random.random()
        if rand < 0.3:
            raise RateLimitError("请求频率超限")
        elif rand < 0.5:
            raise TimeoutError("请求超时")
        else:
            return f"响应: {prompt}"


# ============================================================
# 3. 基本结构
# ============================================================

client = MockClient()
prompt = "你好"

try:
    res = client.generate('你好')
except RateLimitError as e:
    print('触发限流：{e}')
except TimeoutError as e:
    print('请求超时：{e}')
except:
    print('其他异常')
else:
    print(f'成功：{res}')
finally:
    print('无法是否异常，都执行')


# ============================================================
# 4. 异常类型层次
# ============================================================

print("""
异常类型层次:
# https://docs.python.org/zh-cn/3.12/library/exceptions.html#exception-hierarchy
BaseException
├── SystemExit       # sys.exit() 触发
├── KeyboardInterrupt # Ctrl+C 触发
└── Exception         # ← 所有常规异常的基类
    ├── ValueError
    ├── TypeError
    ├── RuntimeError
    └── ...
""")


class LLMError(Exception):
    """大模型异常基类"""
    pass

# 网络层异常
class NetworkError(LLMError):
    """网络相关错误"""
    pass

class TimeoutError(NetworkError):
    """请求超时"""
    pass

class ConnectionError(NetworkError):
    """连接失败"""
    pass

# API 层异常
class APIError(LLMError):
    """API 调用错误"""
    pass

class RateLimitError(APIError):
    """限流（可重试）"""
    pass

class AuthError(APIError):
    """认证失败（不可重试）"""
    pass

class InvalidRequestError(APIError):
    """参数错误（不可重试）"""
    pass



def call_llm(prompt, api_key):
    if not api_key:
        raise AuthError("API Key 不能为空")
    if len(prompt) > 4000:
        raise InvalidRequestError("提示词长度超限")
    # ... 实际调用

# 使用方可以根据异常类型精准处理
# 调用
api_key = 'sk-xxx'
try:
    result = call_llm('你好啊',api_key)
    print(result)
except AuthError as e:
    print('请检查 API KEY')
except RateLimitError:
    print('限流了')
except InvalidRequestError as e:
    print(f'检查参数,太长了,{e}')
except Exception as e:
    print(f'其他异常:{e}')