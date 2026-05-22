# 🔄 蓝鹰AI网关 - 迁移指南
# BlueEagle AI Gateway - Migration Guide

## 从 OpenAI 官方迁移 | Migrating from OpenAI Official

### Python

```python
# ❌ 修改前 - OpenAI 官方
from openai import OpenAI
client = OpenAI(api_key="sk-xxx")

# ✅ 修改后 - 蓝鹰AI网关（仅改一行！）
from openai import OpenAI
client = OpenAI(
    api_key="YOUR_BLUEEAGLE_KEY",    # 替换为蓝鹰API Key
    base_url="https://ahg.codes/v1"  # 替换base_url
)
```

### Node.js

```javascript
// ❌ 修改前 - OpenAI 官方
const client = new OpenAI({ apiKey: 'sk-xxx' });

// ✅ 修改后 - 蓝鹰AI网关（仅改一行！）
const client = new OpenAI({
  apiKey: 'YOUR_BLUEEAGLE_KEY',     // 替换为蓝鹰API Key
  baseURL: 'https://ahg.codes/v1'   // 替换baseURL
});
```

### cURL

```bash
# ❌ 修改前
curl https://api.openai.com/v1/chat/completions \
  -H "Authorization: Bearer sk-xxx" ...

# ✅ 修改后（仅改URL和Key）
curl https://ahg.codes/v1/chat/completions \
  -H "Authorization: Bearer YOUR_BLUEEAGLE_KEY" ...
```

### 环境变量方式（推荐）

```bash
# 设置环境变量
export OPENAI_API_KEY="YOUR_BLUEEAGLE_KEY"
export OPENAI_BASE_URL="https://ahg.codes/v1"

# 无需修改任何代码，所有使用 OpenAI SDK 的项目自动生效！
```

## 从其他中转站迁移 | Migrating from Other Proxies

如果你已经在使用其他中转站，迁移到蓝鹰AI网关同样简单：

1. **替换 API Key** — 在 [https://ahg.codes](https://ahg.codes) 注册并获取新Key
2. **替换 base_url** — 将 `base_url` 改为 `https://ahg.codes/v1`
3. **测试验证** — 运行一次简单调用确认连通性
4. **完成迁移** — 无需修改其他代码

## 兼容性说明 | Compatibility

### ✅ 完全兼容的功能

- Chat Completions（对话补全）
- Streaming（流式输出）
- Function Calling（函数调用）
- JSON Mode（JSON模式）
- Vision（图像理解）
- Embeddings（向量嵌入）
- Models（模型列表查询）
- Token Usage（用量统计）

### 📌 注意事项

- 部分高级参数可能因模型差异而表现不同
- 建议迁移后进行功能测试以确保一致性
- 如遇兼容性问题，请联系客服：[https://ahg.codes](https://ahg.codes)

## 常见框架配置 | Framework Configuration

### LangChain

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o",
    api_key="YOUR_BLUEEAGLE_KEY",
    base_url="https://ahg.codes/v1"
)
```

### LlamaIndex

```python
from llama_index.llms.openai import OpenAI

llm = OpenAI(
    model="gpt-4o",
    api_key="YOUR_BLUEEAGLE_KEY",
    api_base="https://ahg.codes/v1"
)
```

### Dify / FastGPT / NextChat

在设置页面中将：
- **API Base URL** 设为: `https://ahg.codes/v1`
- **API Key** 设为你的蓝鹰API Key

---

> 🎉 迁移仅需 **1分钟**，零代码改动（仅改配置）！
>
> 🎉 Migration takes only **1 minute** — zero code changes, just config!
