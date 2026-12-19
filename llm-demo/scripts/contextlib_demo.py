from contextlib import suppress
import os 

# 忽略指定异常
with suppress(FileNotFoundError):
    os.remove("temp.log")
# 文件不存在也不报错

with suppress(ValueError, TypeError):
    int("invalid")
# 不抛出异常


from contextlib import redirect_stdout
import io

f = io.StringIO()
with redirect_stdout(f):
    print("这条输出被捕获")
print(f.getvalue())  # 输出被捕获

# 重定向到文件
with redirect_stdout(open("data/output.log", "w",encoding='utf-8')):
    print("写入日志文件")