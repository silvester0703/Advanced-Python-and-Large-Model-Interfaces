import json
import time
import requests
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional


class DeepSeekClient:
    """DeepSeek API 真实客户端"""
    
    def __init__(self, api_key: str, base_url: str = "https://api.deepseek.com/v1"):
        self.api_key = api_key
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        })
    
    def create_request(self, prompt: str, max_tokens: int = 100) -> Dict[str, Any]:
        """构建 API 请求"""
        return {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_tokens": max_tokens,
            "stream": False
        }
    
    def send_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """发送请求到 DeepSeek API"""
        try:
            response = self.session.post(
                f"{self.base_url}/chat/completions",
                json=request,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.Timeout:
            return {"error": "请求超时"}
        except requests.exceptions.ConnectionError:
            return {"error": "网络连接失败"}
        except requests.exceptions.HTTPError as e:
            return {"error": f"HTTP 错误: {e}"}
        except Exception as e:
            return {"error": f"未知错误: {e}"}
    
    def extract_content(self, response: Dict[str, Any]) -> str:
        """从响应中提取回复内容"""
        if "error" in response:
            return f"❌ {response['error']}"
        try:
            choices = response.get("choices", [])
            if choices:
                return choices[0].get("message", {}).get("content", "无回复内容")
            return "响应格式异常"
        except Exception as e:
            return f"解析失败: {e}"


class RequestLogger:
    """API 请求日志记录器（JSONL 格式）"""
    
    def __init__(self, log_path: Path):
        self.log_path = log_path
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
    
    def log_request(self, request: dict, response: dict, duration: float, status: str = "success"):
        """记录单次请求"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "request": request,
            "response": response,
            "duration_ms": round(duration * 1000, 2),
            "status": status
        }
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
    
    def get_statistics(self) -> dict:
        """读取日志并生成统计"""
        total = 0
        success = 0
        failed = 0
        total_duration = 0.0
        
        if not self.log_path.exists():
            return {"total_requests": 0, "success": 0, "failed": 0, "avg_duration_ms": 0}
        
        with open(self.log_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                entry = json.loads(line)
                total += 1
                if entry.get("status") == "success":
                    success += 1
                    total_duration += entry.get("duration_ms", 0)
                else:
                    failed += 1
        
        return {
            "total_requests": total,
            "success": success,
            "failed": failed,
            "avg_duration_ms": total_duration / success if success > 0 else 0
        }


# ============ 运行示例 ============
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    # 加载环境变量
    load_dotenv()
    API_KEY = os.getenv("DEEPSEEK_API_KEY")
    
    if not API_KEY:
        print("❌ 请设置 DEEPSEEK_API_KEY 环境变量")
        print("   方式一：创建 .env 文件，写入 DEEPSEEK_API_KEY=sk-xxx")
        print("   方式二：直接替换代码中的 API_KEY 值")
        exit(1)
    
    # 1. 创建 DeepSeek 客户端
    client = DeepSeekClient(API_KEY)
    
    # 2. 创建日志记录器（路径自动创建）
    logger = RequestLogger(Path("logs/api_requests.jsonl"))
    
    # 3. 模拟 5 次请求
    questions = [
        "请介绍一下人工智能",
        "Python 的 GIL 是什么",
        "什么是机器学习",
        "如何学习编程",
        "请推荐一本 Python 入门书籍"
    ]
    
    print("=" * 50)
    print("🚀 开始调用 DeepSeek API")
    print("=" * 50)
    
    for i, question in enumerate(questions, 1):
        print(f"\n📝 第 {i} 次请求: {question}")
        
        request = client.create_request(question)
        start = time.time()
        response = client.send_request(request)
        duration = time.time() - start
        
        # 判断是否成功
        if "error" in response:
            status = "failed"
            content = f"❌ {response['error']}"
            print(f"   ❌ 失败: {response['error']}")
        else:
            status = "success"
            content = client.extract_content(response)
            print(f"   ✅ 成功: {content[:50]}...")
            print(f"   ⏱️  耗时: {duration:.2f}s")
        
        # 记录日志
        logger.log_request(request, response, duration, status)
    
    # 查看统计
    stats = logger.get_statistics()
    print("\n" + "=" * 50)
    print("📊 请求统计")
    print("=" * 50)
    print(json.dumps(stats, indent=2, ensure_ascii=False))
    print(f"\n📁 日志文件: {logger.log_path}")