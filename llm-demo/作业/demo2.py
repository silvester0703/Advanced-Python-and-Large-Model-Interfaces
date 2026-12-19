import json
from pathlib import Path

def convert_json_to_jsonl(input_data: dict, output_path: Path):
    """
    将普通 JSON 格式转换为 JSONL 格式
    假设数据位于 input_data['dataset'] 中
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 获取数据集列表，如果不存在则使用空列表
    dataset = input_data.get("dataset", [])
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in dataset:
            # 将每个对象序列化为一行
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    print(f"转换完成！共写入 {len(dataset)} 条记录到 {output_path}")

if __name__ == "__main__":
    # --- 输入数据 ---
    input_data = {
        "dataset": [
            {"id": 1, "question": "Q1", "answer": "A1"},
            {"id": 2, "question": "Q2", "answer": "A2"},
            {"id": 3, "question": "Q3", "answer": "A3"}
        ],
        "metadata": {"version": "1.0", "total": 3}
    }
    
    output_file = Path("./demo2_data/output.jsonl")
    
    print("开始转换...")
    convert_json_to_jsonl(input_data, output_file)
    
    print("-" * 20)
    print("生成的 JSONL 内容:")
    with open(output_file, 'r') as f:
        print(f.read())