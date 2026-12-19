import json
from pathlib import Path

def filter_jsonl(
    input_path: Path,
    output_path: Path,
    required_fields: list
) -> dict:
    """
    读取 JSONL，只保留包含所有 required_fields 的数据
    
    Returns:
        {"total": 总行数, "valid": 有效行数, "invalid": 无效行数}
    """
    stats = {"total": 0, "valid": 0, "invalid": 0}
    
    # 确保输出目录存在
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(input_path, 'r', encoding='utf-8') as infile, \
         open(output_path, 'w', encoding='utf-8') as outfile:
        
        for line in infile:
            line = line.strip()
            if not line:
                continue
                
            stats["total"] += 1
            
            try:
                data = json.loads(line)
                
                # 检查是否包含所有必需字段
                if all(field in data for field in required_fields):
                    outfile.write(json.dumps(data, ensure_ascii=False) + '\n')
                    stats["valid"] += 1
                else:
                    stats["invalid"] += 1
                    
            except json.JSONDecodeError:
                # 如果行不是有效的 JSON，也视为无效
                stats["invalid"] += 1
                
    return stats

if __name__ == "__main__":
    # --- 准备测试数据 ---
    test_dir = Path("./demo1_data")
    test_dir.mkdir(exist_ok=True)
    input_file = test_dir / "input.jsonl"
    output_file = test_dir / "output.jsonl"
    
    # 写入一些混合数据
    with open(input_file, 'w', encoding='utf-8') as f:
        f.write('{"id": 1, "name": "Alice", "age": 25}\n')       # Valid
        f.write('{"id": 2, "name": "Bob"}\n')                     # Valid
        f.write('{"id": 3, "age": 30}\n')                         # Invalid (missing name)
        f.write('not a json\n')                                   # Invalid (parse error)
        f.write('{"id": 4, "name": "David", "score": 90}\n')     # Valid

    print(f"正在处理文件: {input_file}")
    result = filter_jsonl(
        input_path=input_file,
        output_path=output_file,
        required_fields=["id", "name"]
    )
    
    print(f"处理结果统计: {result}")
    print("-" * 20)
    print("过滤后的内容:")
    with open(output_file, 'r') as f:
        print(f.read())
