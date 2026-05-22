"""
蓝鹰AI网关 - Gemini系列调用示例
BlueEagle AI Gateway - Gemini Series Example

官方文档: https://ahg.codes
"""

from openai import OpenAI

# 初始化客户端 - Gemini模型通过OpenAI兼容接口调用
client = OpenAI(
    api_key="YOUR_API_KEY",        # 替换为你的API Key
    base_url="https://ahg.codes/v1" # 蓝鹰AI网关统一接入地址
)

def chat_gemini():
    """Gemini对话补全示例"""
    response = client.chat.completions.create(
        model="gemini-2.5-pro",  # 支持: gemini-2.5-pro, gemini-2.5-flash, gemini-2.0-flash, gemini-1.5-pro
        messages=[
            {"role": "system", "content": "你是一个数据分析专家。"},
            {"role": "user", "content": "请解释什么是大语言模型的Token，以及它如何影响API调用成本。"}
        ],
        temperature=0.7,
        max_tokens=2048
    )
    
    print(f"模型: {response.model}")
    print(f"回复: {response.choices[0].message.content}")
    print(f"Token用量 - 输入: {response.usage.prompt_tokens}, 输出: {response.usage.completion_tokens}")
    return response


if __name__ == "__main__":
    print("=" * 60)
    print("🦅 蓝鹰AI网关 - Gemini系列调用示例")
    print("=" * 60)
    
    print("\n--- Gemini 对话 ---")
    chat_gemini()
