---
name: zh-doc-writing
description: Write or revise documentation primarily in Simplified Chinese while preserving only necessary English terms. Use when Codex needs to create or edit README files, design docs, API docs, migration guides, runbooks, delivery notes, installation guides, release notes, or other prose-heavy documentation that should default to Chinese except for required technical terminology, commands, identifiers, paths, and literal protocol or error text.
---

# Zh Doc Writing

默认用简体中文编写或改写文档。

## 遵循语言规则

- 用简体中文写标题、段落、说明文字、步骤、结论和表格说明。
- 保留必要术语的英文原文，不要强行翻译代码或协议层面的字面量。
- 如果用户明确要求英文、双语或其他语言，优先服从用户的直接要求。

## 保持原文的内容

原样保留下列内容，不要翻译、不改写大小写、不替换格式：

- 命令、脚本、代码块、配置片段
- 类名、函数名、变量名、字段名、枚举值、接口名
- 文件名、目录路径、URL、URI、镜像名、库名、框架名、产品名
- 环境变量、配置键、HTTP 方法、状态码、协议名
- 日志、报错、异常栈、响应体中的原始英文消息

## 处理术语

- 对常见技术概念，优先使用自然中文表达。
- 对不宜翻译或翻译后会失真的词，保留英文术语。
- 对既需要准确性又需要可读性的词，首次出现时使用“中文（English）”形式，后文保持一种叫法即可。
- 不要为了显得专业而堆砌英文；能用清晰中文说清的内容就用中文。

## 编写文档时执行

1. 先区分“解释性文字”和“必须保真的字面量”。
2. 把解释性文字改写为自然、直接、可交付的中文。
3. 把必须保真的字面量原样保留在正文、列表、表格或代码块中。
4. 检查标题、段落连接句、步骤说明是否仍残留不必要的英文。

## 输出约束

- 不要把整段正文写成中英混杂，除非那一段本身是在解释术语对照。
- 不要翻译用户项目里的真实标识符。
- 不要翻译代码块里的注释之外的内容。
- 对英文报错、日志或协议文本，可以在下一句补中文解释，但原文要保留。
