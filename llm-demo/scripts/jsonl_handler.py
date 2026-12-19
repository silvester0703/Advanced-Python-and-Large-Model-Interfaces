import json
from pathlib import Path
from typing import Any, Dict
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class JSONLHandler:
    """生产级 JSONL 处理器"""
    # 接收一个 Path 对象作为文件路径，存储到实例变量中。
    def __init__(self, file_path: Path):
        self.file_path = file_path
    
    def write_line(self, data: Dict[str, Any]):
        """写入一行（支持追加）"""
        try:
            with open(self.file_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(data, ensure_ascii=False) + "\n")
        except Exception as e:
            logger.error(f"写入失败: {e}")
            raise
    
    def read_lines(self):
        """逐行读取（生成器）"""
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        yield json.loads(line)
                    except json.JSONDecodeError as e:
                        logger.warning(f"第 {line_num} 行 JSON 解析失败: {e}")
                        continue
        except FileNotFoundError:
            logger.error(f"文件不存在: {self.file_path}")
            raise
    
    def count_lines(self) -> int:
        """统计有效行数（高效）"""
        count = 0
        with open(self.file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    count += 1
        return count

# 使用示例
handler = JSONLHandler(Path("data/train.jsonl"))

# 写入
handler.write_line({"id": 1, "text": "第一条"})
handler.write_line({"id": 2, "text": "第二条"})
handler.write_line({"id": 3, "text": "第三条"})

# 读取
for data in handler.read_lines():
    print(data)

print(f"总行数: {handler.count_lines()}")