# 🤖 蓝鹰AI网关 - 支持模型列表
# BlueEagle AI Gateway - Supported Models

## ✅ 已支持模型 | Supported Models

### OpenAI GPT 系列

| 模型ID Model ID | 上下文长度 Context | 推荐场景 Recommended For |
|:---|:---:|:---|
| `gpt-4o` | 128K | 通用对话、代码生成、数据分析 |
| `gpt-4o-mini` | 128K | 轻量级任务、快速响应 |
| `gpt-4-turbo` | 128K | 复杂推理、长文本处理 |
| `gpt-3.5-turbo` | 16K | 简单任务、低成本场景 |
| `o1` | 200K | 深度推理、数学、编程 |
| `o1-mini` | 128K | 推理任务、性价比之选 |
| `o3-mini` | 200K | 高级推理、编程竞赛 |

### Anthropic Claude 系列

| 模型ID Model ID | 上下文长度 Context | 推荐场景 Recommended For |
|:---|:---:|:---|
| `claude-4-sonnet` | 200K | 通用对话、编程、写作 |
| `claude-4-opus` | 200K | 复杂分析、深度推理 |
| `claude-3.5-sonnet` | 200K | 编程、分析、创意写作 |
| `claude-3.5-haiku` | 200K | 快速响应、轻量任务 |
| `claude-3-opus` | 200K | 复杂推理、长文本 |

### Google Gemini 系列

| 模型ID Model ID | 上下文长度 Context | 推荐场景 Recommended For |
|:---|:---:|:---|
| `gemini-2.5-pro` | 1M | 超长文本、复杂推理 |
| `gemini-2.5-flash` | 1M | 快速响应、大规模处理 |
| `gemini-2.0-flash` | 1M | 通用任务、高性价比 |
| `gemini-1.5-pro` | 2M | 超长上下文处理 |

### Antigravity 系列

| 模型ID Model ID | 说明 Description |
|:---|:---|
| Antigravity 全系列 | Antigravity 模型完整支持 |

## 🔜 即将支持 | Coming Soon

| 模型系列 Series | 预计上线时间 ETA |
|:---|:---|
| DeepSeek (V3, R1) | 即将上线 |
| 通义千问 Qwen (Max, Plus) | 即将上线 |
| Meta Llama (3, 3.1) | 即将上线 |

## 📡 调用方式 | How to Call

所有模型均使用 **OpenAI 兼容接口** 调用，格式统一：

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

# 只需更改 model 参数即可切换不同模型
response = client.chat.completions.create(
    model="gpt-4o",  # 或 claude-4-sonnet, gemini-2.5-pro 等
    messages=[{"role": "user", "content": "Hello!"}]
)
```

## 📌 注意事项 | Notes

1. 所有模型均通过统一的 `https://ahg.codes/v1` 端点访问
2. 模型ID请使用上表中的标准ID
3. 不同模型的上下文长度和参数限制可能不同
4. 新模型上线后会第一时间更新本文档

---

> 🌐 最新模型列表请访问官网查看: [https://ahg.codes](https://ahg.codes)
