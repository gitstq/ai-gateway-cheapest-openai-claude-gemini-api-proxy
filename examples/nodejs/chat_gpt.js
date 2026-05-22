/**
 * 蓝鹰AI网关 - GPT系列调用示例
 * BlueEagle AI Gateway - GPT Series Example
 *
 * 官方文档: https://ahg.codes
 */

import OpenAI from 'openai';

// 初始化客户端
const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',         // 替换为你的API Key
  baseURL: 'https://ahg.codes/v1' // 蓝鹰AI网关统一接入地址
});

async function chatCompletion() {
  console.log('\n--- GPT-4o 基础对话 ---');

  const response = await client.chat.completions.create({
    model: 'gpt-4o', // 支持: gpt-4o, gpt-4o-mini, gpt-4-turbo, gpt-3.5-turbo, o1, o1-mini, o3-mini
    messages: [
      { role: 'system', content: '你是一个专业的AI助手。' },
      { role: 'user', content: '请用一句话介绍蓝鹰AI网关的核心优势。' }
    ],
    temperature: 0.7,
    max_tokens: 1024
  });

  console.log(`模型: ${response.model}`);
  console.log(`回复: ${response.choices[0].message.content}`);
  console.log(`Token用量 - 输入: ${response.usage?.prompt_tokens}, 输出: ${response.usage?.completion_tokens}`);
}

async function multiTurnChat() {
  console.log('\n--- 多轮对话 ---');

  const messages = [
    { role: 'system', content: '你是一个JavaScript编程专家。' }
  ];

  // 第一轮
  messages.push({ role: 'user', content: '什么是Promise？' });
  const response1 = await client.chat.completions.create({
    model: 'gpt-4o',
    messages
  });
  console.log(`助手: ${response1.choices[0].message.content}\n`);

  // 第二轮（携带上下文）
  messages.push({ role: 'assistant', content: response1.choices[0].message.content });
  messages.push({ role: 'user', content: '能给我一个async/await的代码示例吗？' });
  const response2 = await client.chat.completions.create({
    model: 'gpt-4o',
    messages
  });
  console.log(`助手: ${response2.choices[0].message.content}`);
}

// 执行
(async () => {
  console.log('='.repeat(60));
  console.log('🦅 蓝鹰AI网关 - GPT系列调用示例');
  console.log('='.repeat(60));

  await chatCompletion();
  await multiTurnChat();
})();
