def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

# 1. 函数可以赋值给变量
speak = shout
print(speak("hello"))  # HELLO
funcA = lambda x:x**2

# 2. 函数可以作为参数传递
def greet(func, text):
    return func(text)

print(greet(shout, "hello"))   # HELLO
print(greet(whisper, "HELLO")) # hello

# 3. 函数可以作为返回值
def get_speak_func(style):
    if style == "loud":
        return shout
    else:
        return whisper

func = get_speak_func("loud")
print(func("hello"))  # HELLO



def outer():
    name = "Python"
    
    def inner():
        print(f"Hello, {name}")
    
    print("outer 执行")
    inner()  # 内部调用

outer()
# outer 执行
# Hello, Python


def outer():
    name = "Python"
    
    def inner():
        return f"Hello, {name}"
    
    return inner  # 返回函数

func = outer()
print(func())  # Hello, Python ← 记住了外部变量 name



def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15

def counter():
    count = 0
    
    def increment():
        nonlocal count  # 修改外部变量需要 nonlocal
        count += 1
        return count
    
    return increment

c1 = counter()
c2 = counter()
print(c1())  # 1
print(c1())  # 2
print(c2())  # 1  ← 独立状态


def memoize(func):
    cache = {}
    
    def wrapper(n):
        if n not in cache:
            cache[n] = func(n)
            print(f"计算 {n}")  # 演示
        return cache[n]
    
    return wrapper

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

fib = memoize(fibonacci)
print(fib(5))
print(fib(5))  # 从缓存读取，不再重复计算