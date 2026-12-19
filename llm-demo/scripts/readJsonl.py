import json
from pathlib import Path

# 定义函数，传入路径，读取文件，返回结果
def read_jsonl(file_path):
    data = []
    with open(file_path,mode='r',encoding='utf-8') as f:
        for line in f:
            # 处理 line ,去除两端空白
            line = line.strip()
            # 如果有数据，则 读取
            if line:
                data.append(json.loads(line))
    # 返回结果
    return data

# 调用函数
if __name__=='__main__':
    file_path = Path('data/train.jsonl')
    data = read_jsonl(file_path)
    print(data)