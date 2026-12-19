import json
import time
from pathlib import Path
from typing import Dict, Any
import requests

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

def run_inference_logging(log_path: Path, num_questions: int = 10):
    """
    执行推理并记录日志
    """
    # 1. 配置 API Key
    API_KEY = "sk-47b1b386cd214b009bf80106166b3774" 
    
    # 2. 创建客户端
    client = DeepSeekClient(API_KEY)
    
    # 3. 定义一组问题
    questions = [
        "请解释什么是量子纠缠？",
        "写一首关于春天的短诗。",
        "Python 中列表和元组的区别是什么？",
        "如何计算圆的面积？",
        "推荐几本经典的科幻小说。",
        "简述第二次世界大战的主要起因。",
        "什么是机器学习中的过拟合？",
        "请翻译这句话：Hello World",
        "给出一个快速排序的 Python 实现思路。",
        "今天天气怎么样？（模拟）"
    ]
    
    # 确保只取前 num_questions 个问题
    questions_to_ask = questions[:num_questions]
    
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    print(f"开始模拟推理，共 {len(questions_to_ask)} 个问题...")
    print(f"日志将保存至: {log_path}")
    print("-" * 30)

    with open(log_path, 'a', encoding='utf-8') as log_file:
        for i, prompt in enumerate(questions_to_ask, 1):
            print(f"[{i}/{len(questions_to_ask)}] 正在提问: {prompt[:20]}...")
            
            # 构建请求
            request_body = client.create_request(prompt)
            
            # 发送请求
            start_time = time.time()
            response_data = client.send_request(request_body)
            duration = time.time() - start_time
            
            # 提取内容用于控制台显示
            content = client.extract_content(response_data)
            print(f"   -> 响应 ({duration:.2f}s): {content[:50]}...")
            
            # 构建日志条目
            log_entry = {
                "id": i,
                "timestamp": time.time(),
                "request_prompt": prompt,
                "response_content": content,
                "duration_seconds": round(duration, 4),
                "raw_response": response_data # 保存完整响应以便调试
            }
            
            # 写入 JSONL
            log_file.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
            
            # 稍微暂停一下，避免触发频率限制
            time.sleep(1)

    print("-" * 30)
    print("所有请求完成。日志已保存。")

if __name__ == "__main__":
    log_file_path = Path("./demo3_data/inference_log.jsonl")
    run_inference_logging(log_file_path, num_questions=10)