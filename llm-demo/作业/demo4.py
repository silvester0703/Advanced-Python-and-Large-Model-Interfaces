"""
LLM 聊天请求校验器

使用 Pydantic v2 定义 ChatRequest 模型，模拟向大模型发送请求时的参数校验。
依赖：pip install "pydantic>=2"
"""

from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator, model_validator


class ChatRequest(BaseModel):
    """大模型聊天请求参数模型"""

    # 只能是这两个模型名，默认 deepseek-chat
    model: Literal["deepseek-chat", "deepseek-coder"] = "deepseek-chat"

    # 消息角色（必填，没有默认值）
    role: Literal["user", "assistant"]

    # 消息内容：长度 1~500
    content: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="消息内容，长度 1~500",
        examples=["你好，请介绍一下你自己"],
    )

    # 采样温度：0.0 ~ 2.0，默认 0.7
    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="采样温度，0.0~2.0",
    )

    # 最大生成 token：1 ~ 8192，默认 2048
    max_tokens: int = Field(
        default=2048,
        ge=1,
        le=8192,
        description="最大生成 token 数，1~8192",
    )

    # 是否流式输出，默认 False
    stream: bool = Field(default=False, description="是否流式输出")

    @field_validator("content")
    @classmethod
    def content_must_not_be_blank(cls, v: str) -> str:
        """content 不能全是空白字符（如 " "、"\\t\\n" 都应报错）"""
        if not v.strip():
            raise ValueError("content 不能全是空白字符")
        return v

    @model_validator(mode="after")
    def max_tokens_limit_when_stream(self) -> "ChatRequest":
        """stream=True 时，max_tokens 不能超过 4096（流式输出限制）"""
        if self.stream and self.max_tokens > 4096:
            raise ValueError(
                f"stream=True 时 max_tokens 不能超过 4096，当前为 {self.max_tokens}"
            )
        return self


# ---------------------------------------------------------------------------
# 测试代码
# ---------------------------------------------------------------------------

def print_validation_error(title: str, exc: ValidationError) -> None:
    """格式化打印 ValidationError 的详细信息"""
    print(f"✅ 已捕获 ValidationError —— {title}")
    for err in exc.errors():
        loc = ".".join(str(p) for p in err["loc"]) or "<model>"
        print(f"   字段: {loc}")
        print(f"   类型: {err['type']}")
        print(f"   说明: {err['msg']}")
        if "input" in err:
            print(f"   输入: {err['input']!r}")
    print()


def expect_failure(title: str, **kwargs) -> None:
    """构造非法参数，期望抛出 ValidationError"""
    print(f">>> 场景：{title}")
    data = {"role": "user", "content": "正常内容"}
    data.update(kwargs)
    print(f"    传入参数: {data}")
    try:
        ChatRequest(**data)
    except ValidationError as e:
        print_validation_error(title, e)
    else:
        # 正常情况下不会走到这里
        print("❌ 未触发校验失败（不符合预期）\n")


if __name__ == "__main__":
    # ---------- 1. 合法请求 ----------
    print("=" * 70)
    print("1. 创建一个合法请求，打印 model_dump() 结果")
    print("=" * 70)

    request = ChatRequest(
        model="deepseek-coder",
        role="user",
        content="用 Python 写一个快速排序",
        temperature=0.3,
        max_tokens=1024,
        stream=False,
    )
    print(request.model_dump())
    print()

    print("=" * 70)
    print("2. 依次触发 4 种校验失败")
    print("=" * 70)

    # ---------- 2.1 model 非法值 ----------
    expect_failure('model 传非法值 "gpt-4"', model="gpt-4")

    # ---------- 2.2 content 全是空格 ----------
    expect_failure("content 全是空格", content="   ")

    # ---------- 2.3 temperature 超出范围 ----------
    expect_failure("temperature 超出范围（3.0）", temperature=3.0)

    # ---------- 2.4 stream=True 且 max_tokens=5000 ----------
    expect_failure("stream=True 且 max_tokens=5000", stream=True, max_tokens=5000)

    # ---------- 补充：合法边界内的流式请求可以通过 ----------
    print("=" * 70)
    print("3. 补充校验：stream=True 且 max_tokens=4096（边界内）应通过")
    print("=" * 70)
    ok = ChatRequest(role="assistant", content="流式回答示例", stream=True, max_tokens=4096)
    print("通过 ✅ ->", ok.model_dump())
