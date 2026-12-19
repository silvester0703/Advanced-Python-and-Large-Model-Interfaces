import json
import re
from pathlib import Path

def clean_and_fix_jsonl(input_path: Path, output_path: Path):
    """
    读取 JSONL，尝试自动修复常见格式错误
    """
    fixed_count = 0
    error_count = 0
    
    with open(input_path, "r", encoding="utf-8") as infile, \
         open(output_path, "w", encoding="utf-8") as outfile:
        
        for line_num, line in enumerate(infile, 1):
            line = line.strip()
            if not line:
                continue
            
            try:
                # 尝试直接解析
                data = json.loads(line)
                outfile.write(json.dumps(data, ensure_ascii=False) + "\n")
                
            except json.JSONDecodeError:
                # 尝试修复常见问题
                fixed_line = line
                
                # 修复1: 将单引号替换为双引号（键）
                fixed_line = re.sub(r"'", '"', fixed_line)
                
                # 修复2: 修复末尾多余逗号
                fixed_line = re.sub(r',\s*}', '}', fixed_line)
                fixed_line = re.sub(r',\s*]', ']', fixed_line)
                
                # 修复3: 修复 True/False/None (Python 风格 → JSON 风格)
                fixed_line = fixed_line.replace("True", "true")
                fixed_line = fixed_line.replace("False", "false")
                fixed_line = fixed_line.replace("None", "null")
                
                try:
                    data = json.loads(fixed_line)
                    outfile.write(json.dumps(data, ensure_ascii=False) + "\n")
                    fixed_count += 1
                    print(f"✅ 第 {line_num} 行修复成功")
                    print(f"   原始: {line}")
                    print(f"   修复: {fixed_line}")
                except json.JSONDecodeError as e:
                    error_count += 1
                    print(f"❌ 第 {line_num} 行无法修复: {e}")
                    print(f"   内容: {line}")
    
    print(f"\n📊 统计: 修复 {fixed_count} 行, 错误 {error_count} 行")


# ============ 使用 ============
if __name__ == "__main__":
    input_path = Path("data/mixed_data.jsonl")
    output_path = Path("data/cleaned_data.jsonl")
    
    clean_and_fix_jsonl(input_path, output_path)