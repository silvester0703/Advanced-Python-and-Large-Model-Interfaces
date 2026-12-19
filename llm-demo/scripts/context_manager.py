class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        """进入 with 块时执行"""
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file  # 赋值给 as 后的变量
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """离开 with 块时执行（无论是否异常）"""
        if self.file:
            self.file.close()
        print(f"文件已关闭，异常类型: {exc_type}")
        # 返回 False 让异常继续传播
        return False

# 使用
with FileManager("data/test.txt", "w") as f:
    f.write("Hello")
# 文件已关闭，异常类型: None

def __exit__(self, exc_type, exc_val, exc_tb):
    # exc_type: 异常类型（如 ValueError）
    # exc_val: 异常实例
    # exc_tb: 异常追踪信息
    # 如果没有异常，三个参数都是 None
    pass

class SuppressError:
    """静默吞掉所有异常"""
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            print(f"吞掉异常: {exc_val}")
        return True  # 返回 True 表示异常已处理

with SuppressError():
    print(1 / 0)  # 不会抛出异常
    print("这行不执行")
print("程序继续运行")