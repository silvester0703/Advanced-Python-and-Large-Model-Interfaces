import json

# 技巧1: 使用 try-except 捕获 JSON 错误
def safe_json_loads(text: str):
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        print(f"❌ JSON 解析错误: {e}")
        print(f"出错位置: 第 {e.lineno} 行, 第 {e.colno} 列")
        print(f"错误内容: {e.doc}")
        return None

# 技巧2: 查看 JSON 解析错误位置
json_str = '{"name": "大模型" "age": 1}'  # 缺少逗号
result = safe_json_loads(json_str)

# 技巧3: 使用 repr() 查看不可见字符
text = '{"name": "test"}\n'
print(repr(text))  # 显示转义字符

# 技巧4: 逐字符调试
def debug_json_parse(text: str):
    """逐字符分析 JSON 字符串"""
    for i, ch in enumerate(text):
        print(f"位置 {i}: '{ch}' (U+{ord(ch):04X})")
        
        # 检查常见问题
        if ch == '\n':
            print(f"  ⚠️ 发现换行符，可能需要转义")
        elif ch == '\t':
            print(f"  ⚠️ 发现制表符，可能需要转义")

# debug_json_parse('{"name": "test\n"}')