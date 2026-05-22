"""
蓝鹰AI网关 - GPT系列调用示例
BlueEagle AI Gateway - GPT Series Example

官方文档: https://ahg.codes
"""

from openai import OpenAI

# 初始化客户端 - 仅需替换 base_url 和 api_key
client = OpenAI(
    api_key="YOUR_API_KEY",        # 替换为你的API Key
    base_url="https://ahg.codes/v1" # 蓝鹰AI网关统一接入地址
)

def chat_completion():
    """基础对话补全示例"""
    response = client.chat.completions.create(
        model="gpt-4o",  # 支持: gpt-4o, gpt-4o-mini, gpt-4-turbo, gpt-3.5-turbo, o1, o1-mini, o3-mini
        messages=[
            {"role": "system", "content": "你是一个专业的AI助手。"},
            {"role": "user", "content": "请用一句话介绍蓝鹰AI网关的核心优势。"}
        ],
        temperature=0.7,
        max_tokens=1024
    )
    
    print(f"模型: {response.model}")
    print(f"回复: {response.choices[0].message.content}")
    print(f"Token用量 - 输入: {response.usage.prompt_tokens}, 输出: {response.usage.completion_tokens}")
    return response


def multi_turn_chat():
    """多轮对话示例"""
    messages = [
        {"role": "system", "content": "你是一个Python编程专家。"}
    ]
    
    # 第一轮
    messages.append({"role": "user", "content": "什么是装饰器？"})
    response1 = client.chat.completions.create(model="gpt-4o", messages=messages)
    print(f"助手: {response1.choices[0].message.content}\n")
    
    # 第二轮（携带上下文）
    messages.append({"role": "assistant", "content": response1.choices[0].message.content})
    messages.append({"role": "user", "content": "能给我一个实际的代码示例吗？"})
    response2 = client.chat.completions.create(model="gpt-4o", messages=messages)
    print(f"助手: {response2.choices[0].message.content}")


if __name__ == "__main__":
    print("=" * 60)
    print("🦅 蓝鹰AI网关 - GPT系列调用示例")
    print("=" * 60)
    
    # 基础调用
    print("\n--- 基础对话 ---")
    chat_completion()
    
    # 多轮对话
    print("\n--- 多轮对话 ---")
    multi_turn_chat()
