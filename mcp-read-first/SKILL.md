---
name: mcp-read-first
description: Prioritize MCP Read for local file inspection and semantic understanding. Use when Codex needs to read source files, configuration files, documentation, logs, scripts, or other local text content, and an MCP Read tool is available in the current session. Prefer MCP Read before shell-based raw file reads, and fall back to shell only for binary, encoding, encryption, hex, BOM, corruption, or tool-unavailable cases.
---

# Mcp Read First

默认把 MCP `Read` 当作本地文件内容读取的第一入口。

## 读取优先级

1. 只要当前会话存在可用的 MCP `Read` 工具，先用它读取文件内容。
2. 先通过 `Read` 建立对源码、配置、文档或日志的语义理解。
3. 只有在 `Read` 不可用或不适用时，才回退到 shell 读取。

## 适用范围

对以下任务优先使用 MCP `Read`：

- 预览源码或配置
- 阅读 README、设计文档、迁移文档、运行说明
- 查看日志、脚本、SQL、YAML、JSON、XML、properties、Markdown
- 理解类、方法、接口、配置项和文档内容

## 读取方式

- 优先读取绝对路径。
- 对大文件优先分段读取，使用 `offset` 和 `limit` 控制范围。
- 先小范围读取关键片段，再决定是否继续扩展范围。
- 需要搜索目标文件时，可以先用 shell 搜索路径，再用 `Read` 打开具体文件。

## 允许回退到 shell 的场景

仅在下列场景改用 shell 原始读取、十六进制读取或其他方式：

- 当前会话没有可用的 MCP `Read`
- 用户明确要求用其他读取方式
- 需要排查编码、乱码、BOM、二进制格式、加密、压缩、损坏
- 需要查看原始字节、十六进制内容或文件系统层面的细节

## 结果冲突时的处理

- 如果 `Read` 与 shell 读取结果不一致，先说明读取链路不同。
- 对源码语义理解，默认以 `Read` 读到的文本内容为主。
- 对底层文件诊断，以更贴近原始字节的检查结果为主。

## 对用户的说明方式

- 当用户询问“你是通过什么方式读取的”时，明确说明是否使用了 MCP `Read`。
- 当本次没有使用 `Read` 时，说明没有使用的原因。
- 不要把 shell 原始读取误说成 MCP 读取。
