from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    """使用生成器实现上下文管理器"""
    f = open(filename, mode, encoding="utf-8")
    try:
        yield f  # 将资源交给 with 块
    finally:
        f.close()  # 确保资源释放

with file_manager("data/test2.txt", "w") as f:
    f.write("Hello")

    @contextmanager
    def my_context():
    # __enter__ 逻辑：获取资源
        resource = open('test.txt', 'w', encoding='utf-8')
    print('打开文件')
    try:
        # yield resource  # 返回值给 as
    finally:
        # __exit__ 逻辑：释放资源（无论是否异常都执行）
        print('关闭文件')
        # resource.close()
        pass