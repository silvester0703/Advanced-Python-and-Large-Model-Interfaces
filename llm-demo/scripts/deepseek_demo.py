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


# ============ 使用示例 ============
if __name__ == "__main__":
    # 1. 配置 API Key
    API_KEY = "sk-47b1b386cd214b009bf80106166b3774"  # 替换成你的真实 Key
    
    # 2. 创建客户端
    client = DeepSeekClient(API_KEY)
    
    # 3. 构建请求
    prompt = "请介绍一下人工智能"
    request = client.create_request(prompt)
    print("=== 请求 JSON ===")
    print(json.dumps(request, indent=2, ensure_ascii=False))
    
    # 4. 发送真实请求
    print("\n⏳ 正在调用 DeepSeek API...")
    start = time.time()
    response = client.send_request(request)
    duration = time.time() - start
    
    # 5. 提取并显示回复
    content = client.extract_content(response)
    print(f"\n=== 响应 (耗时 {duration:.2f}s) ===")
    print(content)
    
    # 6. 显示完整响应（可选）
    print("\n=== 完整响应 JSON ===")
    print(json.dumps(response, indent=2, ensure_ascii=False))