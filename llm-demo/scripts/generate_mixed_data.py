import json
from pathlib import Path

# 准备数据（包含正常行和错误行）
data = [
    '{"id": 1, "text": "正常数据1"}',
    '{"id": 2, "text": "正常数据2"}',
    '{"id": 3, "text": "正常数据3"',  # ❌ 缺少右括号
    '{"id": 4, "text": "正常数据4"}',
    '{id: 5, "text": "正常数据5"}',   # ❌ 键没有用双引号
    '{"id": 6, "text": "正常数据6"}',
    '{"id": 7, "text": "正常数据7"}',
    '{"id": 8, "text": "正常数据8",}', # ❌ 末尾有多余逗号
    '{"id": 9, "text": "正常数据9"}',
    '{"id": 10, "text": "正常数据10"}',
]

# 写入文件
file_path = Path("data/mixed_data.jsonl")
file_path.parent.mkdir(parents=True, exist_ok=True)

with open(file_path, "w", encoding="utf-8") as f:
    for line in data:
        f.write(line + "\n")

print(f"✅ 已生成 {len(data)} 行数据到 {file_path}")
print("  其中第 3、5、8 行是错误数据")