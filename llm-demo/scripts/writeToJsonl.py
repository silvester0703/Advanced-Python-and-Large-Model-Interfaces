# 1.3.4 JSONL 读写操作

import json


# 准备数据（大模型指令微调格式）
data = [
    {"instruction": "翻译成英文", "input": "你好", "output": "Hello"},
    {"instruction": "翻译成英文", "input": "世界", "output": "World"},
    {"instruction": "翻译成英文", "input": "人工智能", "output": "Artificial Intelligence"},
]

# 想要把文件都写入到指定的 data 目录下
# --- 写法1：os 判断，如果不存在则创建
# import os
# if not os.path.exists('data'):
#     os.mkdir('data')

# with open('data/train.jsonl',mode='w',encoding='utf-8') as f:
#     for each in data:
#         eachstr = json.dumps(each,ensure_ascii=False)
#         f.write(eachstr + '\n')

# --- 写法1 : os 判断，如果不存在则创建
import os
if not os.path.exists('data'):
    os.mkdir('data')
with open('data/train.jsonl',mode='w',encoding='utf-8') as f:
    for each in data:
        # 每行转为json字符串，且保留中文
        eachstr = json.dumps(each,ensure_ascii=False)
        # 写入时 拼接 换行
        f.write(eachstr + '\n')


