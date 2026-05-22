"""
蓝鹰AI网关 - 流式输出示例
BlueEagle AI Gateway - Streaming Example

官方文档: https://ahg.codes
"""

from openai import OpenAI

# 初始化客户端
client = OpenAI(
    api_key="YOUR_API_KEY",        # 替换为你的API Key
    base_url="https://ahg.codes/v1" # 蓝鹰AI网关统一接入地址
)


def streaming_chat(model="gpt-4o"):
    """流式对话示例 - 实时输出Token"""
    print(f"\n🦅 流式调用 [{model}]")
    print("-" * 50)
    
    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "请用100字介绍蓝鹰AI网关的三大核心优势。"}
        ],
        stream=True,  # 开启流式输出
        temperature=0.7
    )
    
    full_content = ""
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            print(content, end="", flush=True)
            full_content += content
    
    print("\n" + "-" * 50)
    print(f"✅ 流式输出完成，共接收 {len(full_content)} 个字符")
    return full_content


def streaming_with_usage():
    """流式输出 + Token用量统计"""
    print(f"\n🦅 流式调用 + 用量统计 [gpt-4o]")
    print("-" * 50)
    
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "What is the BlueEagle AI Gateway?"}
        ],
        stream=True,
        stream_options={"include_usage": True}  # 包含用量信息
    )
    
    full_content = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
            full_content += chunk.choices[0].delta.content
        
        # 流式结束时获取用量
        if chunk.usage:
            print(f"\n\n📊 Token用量:")
            print(f"   输入: {chunk.usage.prompt_tokens}")
            print(f"   输出: {chunk.usage.completion_tokens}")
            print(f"   总计: {chunk.usage.total_tokens}")
    
    print("-" * 50)


if __name__ == "__main__":
    print("=" * 60)
    print("🦅 蓝鹰AI网关 - 流式输出示例")
    print("=" * 60)
    
    # GPT-4o 流式
    streaming_chat("gpt-4o")
    
    # Claude 流式
    streaming_chat("claude-4-sonnet")
    
    # 流式 + 用量统计
    streaming_with_usage()
