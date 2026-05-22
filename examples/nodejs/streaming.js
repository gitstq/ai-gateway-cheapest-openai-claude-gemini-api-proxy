/**
 * 蓝鹰AI网关 - 流式输出示例
 * BlueEagle AI Gateway - Streaming Example
 *
 * 官方文档: https://ahg.codes
 */

import OpenAI from 'openai';

// 初始化客户端
const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',         // 替换为你的API Key
  baseURL: 'https://ahg.codes/v1' // 蓝鹰AI网关统一接入地址
});

async function streamingChat(model = 'gpt-4o') {
  console.log(`\n🦅 流式调用 [${model}]`);
  console.log('-'.repeat(50));

  const stream = await client.chat.completions.create({
    model,
    messages: [
      { role: 'user', content: '请用100字介绍蓝鹰AI网关的三大核心优势。' }
    ],
    stream: true, // 开启流式输出
    temperature: 0.7
  });

  let fullContent = '';
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || '';
    process.stdout.write(content);
    fullContent += content;
  }

  console.log('\n' + '-'.repeat(50));
  console.log(`✅ 流式输出完成，共接收 ${fullContent.length} 个字符`);
}

// 执行
(async () => {
  console.log('='.repeat(60));
  console.log('🦅 蓝鹰AI网关 - 流式输出示例');
  console.log('='.repeat(60));

  // GPT-4o 流式
  await streamingChat('gpt-4o');

  // Claude 流式
  await streamingChat('claude-4-sonnet');

  // Gemini 流式
  await streamingChat('gemini-2.5-pro');
})();
