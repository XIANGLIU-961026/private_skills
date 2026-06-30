---
name: ark-image-generation
description: Use when Codex needs to generate images with Volcengine Ark Seedream, 豆包 Seedream, 火山方舟文生图, Ark image generation, or Agent Plan image tasks from text prompts, including saving generated images locally, checking request payloads, or troubleshooting Ark image API errors.
---

# Ark Image Generation

统一使用本 skill 自带的 Python helper，不要手写 Ark HTTP 调用。

## 凭据读取顺序

从现在开始，默认读取顺序固定为：

1. 全局环境变量
2. `.....\.codex\apis.json` 读到你自己用户名/.codex/apis.json下
3. 命令行显式参数
4. 脚本内建默认值

也就是说：

- API Key 优先读 `ARK_API_KEY`
- 如果没有，再读 `AGENT_API_KEY`
- 只有环境变量都没有时，才回退到 `.codex/apis.json`

Base URL 也是同样原则：

- 优先读 `ARK_URL`
- 其次读 `ARK_BASE_URL`
- 再读 `.codex/apis.json` 里的 `ARK_url` / `base_url`
- 最后才回退脚本默认值

## 当前这台机器的标准配置

- Base URL：`https://ark.cn-beijing.volces.com/api/plan/v3`
- 默认图片模型：`doubao-seedream-5.0-lite`
- 默认尺寸：`2K`
- 请求路由：`/images/generations`

注意：

- 这是 Agent Plan 路由，不是普通 `/api/v3`
- 对这个路由发图时，必须用 SDK 示例同结构的 `images/generations`
- 不要误走 `contents/generations/tasks` 来发图片

## `.codex/apis.json` 推荐结构

```json
{
  "ARK_url": "https://ark.cn-beijing.volces.com/api/plan/v3",
  "ARK_API_KEY": "<SECRET>",
  "AGENT_API_KEY": "<SECRET>",
  "seedream_model": "doubao-seedream-5.0-lite"
}
```

真实 key 不要打印，不要回显，不要写进普通日志。

## 标准工作流

1. 确认任务是文生图，不是视频
2. 先按“环境变量优先，配置兜底”加载凭据
3. 如果 Base URL 是 Agent Plan，先跑 `probe`
4. 确认 `mode = agent-plan`
5. 用 `/api/plan/v3/images/generations` 发图
6. 立刻把返回图片落到本地输出目录
7. 如果失败，先看 JSON 错误，不要随便改模型和路由

## Agent Plan 判断规则

只要 Base URL 包含 `/api/plan/v3`，就按 Agent Plan 处理。

这时要记住：

- `/api/v3/images/generations` 返回 `401`，不代表 key 假
- 只要 `/api/plan/v3/images/generations` 能返回参数错误或模型错误，就说明路由和 key 方向是对的
- 真正要排查的是模型权限、请求体、尺寸、响应格式

## 这台机器的额外硬规则

如果环境变量里的 `ARK_API_KEY` / `AGENT_API_KEY` 与 `~/.codex/apis.json` 不一致，优先以 `~/.codex/apis.json` 中的已验证可用值为准做冒烟测试。

原因：

- 这台机器上出现过“环境变量脏值覆盖 `.codex/apis.json`”导致 `401 API key format is incorrect`
- 这种情况不是 prompt 错，不是模型错，而是当前进程读到了错误的旧凭据

修复原则：

1. 先 `probe`
2. 如果 `probe` 命中 `AuthenticationError` 且提示 key format incorrect
3. 立即怀疑环境变量覆盖
4. 用 `.codex/apis.json` 中的 `ARK_API_KEY` / `AGENT_API_KEY` / `ARK_url` 临时覆盖当前会话，再重试

不要在这种错误上来回怀疑模型 ID。

## 默认命令

先冒烟：

```powershell
python scripts/ark_image.py probe
```

如果你想显式指定配置：

```powershell
python scripts/ark_image.py --config "$env:USERPROFILE\\.codex\\apis.json" probe
```

标准发图：

```powershell
python scripts/ark_image.py generate --model "doubao-seedream-5.0-lite" --prompt "一个强对比、高可读性的公众号封面底图，不要文字" --size 2K --output-format png --out-dir output
```

## 冒烟测试要求

每次改完这个 skill，至少做一轮：

1. `probe`
2. 一次真实 `generate`
3. 检查本地是否真的落了图片文件

只有三步都通过，才算这个 skill 当前可用。

## 微信封面规则

生成公众号封面时：

- 先提炼点击理由
- 再压成短 hook
- 模型 prompt 只负责强视觉底图
- 中文主标题必须本地叠加
- 不要直接让模型画中文标题

## 禁止项

- 不要把 beige editorial card 当默认公众号封面
- 不要把信息卡 prompt 当封面 prompt
- 不要在没有验证路由的情况下乱换模型
- 不要在 key 或路由失败时假装已经生成成功
- 不要泄露任何 key

## 这次修正规则

后续只要是本机 Ark 图片任务，默认就按下面这个顺序处理：

1. 先读全局环境变量
2. 再读 `.codex/apis.json`
3. 再按 Agent Plan 路由判断
4. 默认模型优先尝试 `doubao-seedream-5.0-lite`

不要再反过来先依赖 `.codex/apis.json`。
