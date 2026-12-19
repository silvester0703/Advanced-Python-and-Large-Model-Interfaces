import json
from pathlib import Path
from typing import List, Dict, Any, Tuple

def read_jsonl_with_error_handling(
    file_path: Path,
    skip_errors: bool = True
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    读取 JSONL 文件，记录错误行
    
    Args:
        file_path: JSONL 文件路径
        skip_errors: 是否跳过错误行
    
    Returns:
        (valid_data, error_records)
    """
    valid_data = []
    error_records = []
    
    with open(file_path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            
            try:
                item = json.loads(line)
                valid_data.append(item)
                
            except json.JSONDecodeError as e:
                error_info = {
                    "line": line_num,
                    "content": line[:100] + "..." if len(line) > 100 else line,
                    "error": str(e)
                }
                error_records.append(error_info)
                
                if not skip_errors:
                    raise ValueError(f"第 {line_num} 行 JSON 解析失败: {e}")
    
    return valid_data, error_records

# 使用示例
file_path = Path("data/mixed_data.jsonl")
valid, errors = read_jsonl_with_error_handling(file_path, skip_errors=True)

print(f"✅ 有效数据: {len(valid)} 条")
print(f"❌ 错误数据: {len(errors)} 条")

if errors:
    print("\n错误详情:")
    for err in errors[:5]:
        print(f"  行 {err['line']}: {err['error']}")
        print(f"  内容: {err['content']}")