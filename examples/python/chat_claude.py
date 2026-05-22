"""
蓝鹰AI网关 - Claude系列调用示例
BlueEagle AI Gateway - Claude Series Example

官方文档: https://ahg.codes
"""

from openai import OpenAI

# 初始化客户端 - Claude模型通过OpenAI兼容接口调用
client = OpenAI(
    api_key="YOUR_API_KEY",        # 替换为你的API Key
    base_url="https://ahg.codes/v1" # 蓝鹰AI网关统一接入地址
)

def chat_claude():
    """Claude对话补全示例"""
    response = client.chat.completions.create(
        model="claude-4-sonnet",  # 支持: claude-4-sonnet, claude-4-opus, claude-3.5-sonnet, claude-3.5-haiku, claude-3-opus
        messages=[
            {"role": "system", "content": "你是一个专业的技术文档撰写专家。"},
            {"role": "user", "content": "请用200字介绍蓝鹰AI网关的核心优势，包括0.09x倍率和1:1充值比例。"}
        ],
        temperature=0.7,
        max_tokens=4096
    )
    
    print(f"模型: {response.model}")
    print(f"回复: {response.choices[0].message.content}")
    print(f"Token用量 - 输入: {response.usage.prompt_tokens}, 输出: {response.usage.completion_tokens}")
    return response


def claude_creative_writing():
    """Claude创意写作示例"""
    response = client.chat.completions.create(
        model="claude-4-opus",
        messages=[
            {"role": "user", "content": "写一首关于AI技术改变世界的短诗（4行）。"}
        ],
        temperature=0.9,
        max_tokens=1024
    )
    
    print(f"模型: {response.model}")
    print(f"诗歌:\n{response.choices[0].message.content}")
    return response


if __name__ == "__main__":
    print("=" * 60)
    print("🦅 蓝鹰AI网关 - Claude系列调用示例")
    print("=" * 60)
    
    # 基础调用
    print("\n--- Claude 对话 ---")
    chat_claude()
    
    # 创意写作
    print("\n--- Claude 创意写作 ---")
    claude_creative_writing()
