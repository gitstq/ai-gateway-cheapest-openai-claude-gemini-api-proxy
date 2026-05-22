#!/bin/bash
# ============================================================
# 蓝鹰AI网关 - cURL调用示例合集
# BlueEagle AI Gateway - cURL Examples Collection
#
# 官方文档: https://ahg.codes
# 使用前请将 YOUR_API_KEY 替换为你的实际API Key
# ============================================================

BASE_URL="https://ahg.codes/v1"
API_KEY="YOUR_API_KEY"

echo "============================================================"
echo "🦅 蓝鹰AI网关 - cURL调用示例"
echo "============================================================"

# --------------------------------------------------
# 1. GPT-4o 基础对话
# --------------------------------------------------
echo ""
echo "--- 1. GPT-4o 基础对话 ---"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello, BlueEagle!"}
    ]
  }' | python3 -m json.tool 2>/dev/null || echo "(请安装jq或python3来格式化输出)"

# --------------------------------------------------
# 2. Claude 4 Sonnet 对话
# --------------------------------------------------
echo ""
echo "--- 2. Claude 4 Sonnet 对话 ---"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {"role": "user", "content": "介绍一下蓝鹰AI网关"}
    ]
  }' | python3 -m json.tool 2>/dev/null

# --------------------------------------------------
# 3. Gemini 2.5 Pro 对话
# --------------------------------------------------
echo ""
echo "--- 3. Gemini 2.5 Pro 对话 ---"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in one sentence."}
    ]
  }' | python3 -m json.tool 2>/dev/null

# --------------------------------------------------
# 4. 流式输出 (Streaming)
# --------------------------------------------------
echo ""
echo "--- 4. GPT-4o 流式输出 ---"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "用50字介绍蓝鹰AI网关"}
    ],
    "stream": true
  }'

# --------------------------------------------------
# 5. 查看可用模型列表
# --------------------------------------------------
echo ""
echo ""
echo "--- 5. 查看可用模型列表 ---"
curl -s "$BASE_URL/models" \
  -H "Authorization: Bearer $API_KEY" | python3 -m json.tool 2>/dev/null

echo ""
echo "============================================================"
echo "✅ 示例执行完毕"
echo "============================================================"
