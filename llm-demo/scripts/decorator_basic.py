def logger(func):
    print(f"装饰 {func.__name__}")  # 定义时执行
    
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__}")
        result = func(*args, **kwargs)
        print(f"返回 {result}")
        return result
    
    return wrapper

# 手动装饰（等价于 @logger）
def say_hello(name):
    return f"Hello, {name}"

say_hello = logger(say_hello)  # 手动包装

say_hello("Tom")
# 调用 say_hello
# 返回 Hello, Tom


@logger
def say_hello2(name):
    return f"Hello, {name}"

say_hello2("Tom")
# 装饰 say_hello  ← 定义时执行
# 调用 say_hello
# 返回 Hello, Tom


def bold(func):
    def wrapper(text):
        return f"**{func(text)}**"
    return wrapper

def italic(func):
    def wrapper(text):
        return f"*{func(text)}*"
    return wrapper

@bold
@italic
def greet(name):
    return f"Hello, {name}"

print(greet("Tom"))  # **Hello, Tom** ？ 
# 实际: **Hello, Tom**  ← 靠近函数的先执行（先 italic 再 bold）

# 等价于：greet = bold(italic(greet))


def logger3(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@logger
def say_hello3(name):
    """问候函数"""
    return f"Hello, {name}"

print(say_hello3.__name__)  # wrapper  ← 被替换了
print(say_hello3.__doc__)   # None     ← 文档丢失



from functools import wraps

def logger4(func):
    @wraps(func)  # 保留原始函数的元信息
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@logger4
def say_hello4(name):
    """问候函数"""
    return f"Hello, {name}"

print(say_hello4.__name__)  # say_hello  ← 保留原名
print(say_hello4.__doc__)   # 问候函数   ← 保留文档


def repeat(count):           # 第1层：接收参数
    def decorator(func):     # 第2层：接收函数
        @wraps(func)
        def wrapper(*args, **kwargs):  # 第3层：接收调用参数
            result = None
            for _ in range(count):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(count=3)
def say(text):
    print(text)

say("你好")
# 你好
# 你好
# 你好


def decorator_name(param1, param2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 使用 param1, param2 和 func
            return func(*args, **kwargs)
        return wrapper
    return decorator


def retry(max_attempts=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    if attempt < max_attempts:
                        print(f"[重试 {attempt}/{max_attempts}] {e}")

                    else:
                        raise last_error
            return None
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.5)
def call_llm_api(prompt):
    import random
    if random.random() < 0.7:
        raise Exception("网络超时")
    return f"响应: {prompt}"

print(call_llm_api("你好"))
# [重试 1/3] 网络超时
# [重试 2/3] 网络超时
# 响应: 你好


class Calculator:
    version = "1.0"
    
    @staticmethod
    def add(a, b):
        """静态方法：不需要 self，不访问类属性"""
        return a + b
    
    @classmethod
    def get_version(cls):
        """类方法：第一个参数是 cls（类本身）"""
        return f"版本: {cls.version}"

print(Calculator.add(1, 2))        # 3
print(Calculator.get_version())    # 版本: 1.0

# 调用方式一致
calc = Calculator()
print(calc.add(1, 2))              # 3
print(calc.get_version())          # 版本: 1.0