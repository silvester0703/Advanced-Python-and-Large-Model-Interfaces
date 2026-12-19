# 1.3.2 Python 内置 JSON 模块基础

import json

# ============ dumps: Python 对象 -> JSON 字符串 ============
data = {
    'model':'qwen3.8-max',
    'temperature':0.8,
    'max_token':100,
    'stream':False
}

json_str=  json.dumps(data)
print(json_str)
print(type(json_str))

# ============ loads: JSON 字符串 -> Python 对象 ============
json_str = '{"model": "qwen3.8-max", "temperature": null, "max_token": 100, "stream": false}'
data = json.loads(json_str)
print(data)
#{'model': 'qwen3.8-max', 'temperature': None, 'max_token': 100, 'stream': False}
print(type(data))

# ============ dump: Python 对象 -> 写入文件 ============
data = {
    "model": "deepseek-flash",
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你好!"}
    ],
    "thinking": {"type": "enabled"},
    "reasoning_effort": "high",
    "stream": False
}
with open('config.json',mode='w',encoding='utf-8') as f:
    json.dump(data,f,ensure_ascii=False,indent=2)

# ============ load: 读取文件 -> Python 对象 ============
with open('config.json',mode='r',encoding='utf-8') as f:
    data2 = json.load(f)
print(data2)



# --- 写法2：用 pathlib.Path
# from pathlib import Path

# outpath = Path('data/train.jsonl')
# outpath.parent.mkdir(parents=True,exist_ok=True)

# with open(outpath,mode='w',encoding='utf-8') as f:
#     for each in data:
#         # 每行转为json字符串，且保留中文
#         eachstr = json.dumps(each,ensure_ascii=False)
#         # 写入时 拼接 换行
#         f.write(eachstr + '\n')