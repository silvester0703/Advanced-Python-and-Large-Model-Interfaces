# 1.3.4 JSONL 读写操作
# 流式处理

import json
from pathlib import Path

def process_large_jsonl(file_path, batch_size=10):    
    '''流式处理 大的jsonl 文件，每次处理 batch_size 批次'''

        # 创建list 用来存放每次读取的数据们
    batch = []
    with open(file_path,mode='r',encoding='utf-8') as f:
        for line_num,line in enumerate(f,1):
            line = line.strip()
            # 如果是空行，跳过这次循环
            if not line:
                continue
            #用try-except 处理，可能出现的异常
            try:
                item = json.loads(line)    
                batch.append(item)
                #判断是否达到batch_size,达到则yield
                if len(batch)>=batch_size:
                    yield batch
                    #重置batch为空，方便下一次再读取
                    batch=[]
            except json.JSONDecodeError as e:
                print(f'=====第{line_num}行解析失败:{e}=====')
                continue

    #正常提交
    yield batch


if __name__=='__main__':
    file_path = Path('data/large_dataset.jsonl')

    result = process_large_jsonl(file_path, batch_size=15)

    # print(next(result))
    # print(next(result))
    # 假设需要读取所有
    for each in result:
        print(f'----- 处理 {len(each)} 条数据 -----')
        print(each)