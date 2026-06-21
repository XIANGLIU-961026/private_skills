---
name: social-push
description: Use when pushing locally prepared WeChat Official Account content from workspace files into the official editor and saving it as a draft, including strict local-to-editor conversion and cover handling.
disable-model-invocation: false
allowed-tools: Bash(agent-browser:*), Bash(jq:*), Bash(osascript:*), Read
---

用户输入: $ARGUMENTS

# Social Push

这个 skill 现在只负责一件事:
把已经在本地准备好的微信公众号内容, 严格转换后推到公众号草稿箱。

它不负责:
- 选题
- 战略判断
- 内容创作
- 配图策划
- 小红书内容生成
- 小红书发布或暂存

以上工作先由 `social-media-workspace-operator` 或其他写作 skill 在本地完成。

## 硬边界

1. 只读取本地文件, 不现场重写内容。
2. 先做“本地成品读取与公众号转换”, 再做浏览器操作。
3. 最终动作只能是保存草稿, 禁止自动点击发表。
4. 不得把原始 markdown 语法直接留进公众号编辑器。
5. 不再负责小红书, 也不再打开或操作小红书发布页。

## 必读顺序

1. `references/本地成品读取与转换总则.md`
2. `references/平台执行回退规则.md`
3. `references/微信公众号Markdown转草稿规则.md`
4. `references/微信公众号文章.md`
5. `references/公众号排版组件映射.md`

## 默认输入源

如果用户给的是发布目录, 按下面优先级读取:
1. `草稿箱正文.txt`
2. `发布稿.md`
3. `images/`
4. `配图方案.md`

## 总流程

1. 确认目标是微信公众号草稿箱。
2. 读取本地标题、正文、配图与封面。
3. 运行本地转换脚本, 先得到结构化 blocks。
4. 按公众号规则检查段落、标题、图片和封面。
5. 连接浏览器并进入公众号编辑页。
6. 将标题写入标题区, 将正文逐块写入正文区。
7. 单独完成封面选择与确认。
8. 保存为草稿。
9. 回报用户草稿已更新, 等待用户自行发布。

## 公众号硬要求

- 不能整篇直接粘贴。
- 标题必须写入可见标题编辑区 `.title-editor__input .ProseMirror`。
- 正文必须写入正文 `ProseMirror`。
- 正文不能重复标题。
- 主节标题必须独立成段。
- 提示型小标题必须独立成段。
- 主节标题默认使用可持久化的行内样式模板: `strong + span(font-size 22px, 深色)`
- 提示型小标题默认使用可持久化的行内样式模板: `strong + span(font-size 16px, 橙色)`
- 连续短句必须在转换阶段合并为自然段, 不能一行一句就直接各成一段。
- 文中图必须按正文顺序真实插入。
- 封面必须单独完成选择流程, 不能只停在弹层。
- 只保存草稿, 不发表。

## 自我修复

如果当前 workflow 失效:
1. 看截图
2. 看真实 DOM
3. 验证新路径
4. 修正对应 `references/*.md`
5. 再继续执行

## 本次固化补充

- 标题写入前先去掉 BOM 等不可见字符。
- 正文图片先按正文顺序反向上传, 再按 blocks 顺序重排进公众号正文。
- 封面不能偷懒用正文首图兜底, 必须优先使用本地 `cover_path` / `01_公众号封面*`。
- 封面流程固定为: 选择图片 -> 下一步 -> 编辑封面 -> 确认 -> 保存为草稿。
- CTA 默认不再用“回复关键词领资料 / SOP / 清单”, 当前账号默认改为关注留存型承接。
- 推荐 CTA: 关注我，后续日常推送与直播带你手把手开发自己的工作流与智能体。
- `已保存 / 手动保存` 提示不再作为唯一成功信号, 公众号后台这一步经常不稳定。
- 当前草稿验证优先看:
  1. 标题已正确写入
  2. 正文 blocks 已完成渲染
  3. 封面预览真实挂上
  4. 封面流程已走到 `save-draft`
