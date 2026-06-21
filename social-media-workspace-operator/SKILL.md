---
name: social-media-workspace-operator
description: Use when planning, drafting, repurposing, or archiving Xiaohongshu, WeChat Official Account, or Douyin content into the local social media workspace without pushing to live platform editors.
---

# Social Media Workspace Operator

## 作用边界

这个 skill 只负责两层:
1. 战略梳理与内容规划
2. 生成并落盘本地内容资产

它不负责:
- 打开浏览器
- 填平台编辑器
- 上传图片到平台
- 保存平台草稿
- 点击发布

所有进入平台后台的动作, 统一交给独立的 `social-push`。
但现在 `social-push` 只负责公众号草稿箱。
小红书不再由 `social-push` 处理。

## 适用场景

- 规划公众号 / 小红书 / 抖音选题
- 写一篇公众号或一条小红书
- 把一篇内容改成多平台版本
- 给内容补导语、分节、CTA、配图方案
- 把内容整理到工作区本地目录

## 核心原则

1. 先看品牌定位, 再写内容。
2. 先确定主 CTA, 再写结尾承接。
3. 一篇内容默认只保留一个主 CTA。
4. 所有成品默认保存到本地 workspace:
   - 正文: `markdown`
   - 草稿辅助文本: `草稿箱正文.txt`
   - 图片: `images/`
   - 配图方案: `配图方案.md`
   - 发布说明: `发布稿.md`
5. 小红书优先做成“图文成品”, 不优先做长正文。
6. 能放进图里的信息, 尽量不要堆回小红书正文。

## 写作前必须确认

每次写作或改写前, 至少确认:
- 目标人群
- 内容支柱
- 当前阶段目标
- 一个主 CTA

如果这四项不清楚, 不直接硬写。

## 平台默认规则

### 公众号

- 标题要让读者看懂“写给谁、解决什么、为什么值得看”
- 导语要完成:
  - 点出现实问题
  - 解释为什么这件事值得看
  - 告诉读者本文能得到什么
- 正文默认要有:
  - 主节标题
  - 提示型小标题
  - 文中理解型配图
  - 明确结尾承接
- 结尾默认优先承接到:
  - 回复关键词领取资料
  - 回复关键词领取模板
  - 回复关键词领取清单

### 小红书

- 小红书只在本地生成规范成品, 不在这里触发发布
- 默认优先图文笔记, 不优先长文模式
- 输出时必须同时给:
  - 3 个标题候选
  - 1 个首屏钩子
  - 1 份短正文
  - 1 份图文页脚本 / 卡片文案
  - 1 个主 CTA
  - 标签与话题建议
  - 配图方案
- 图文页要承载核心信息:
  - 步骤
  - 清单
  - 对比
  - 误区
  - 结论
- 正文只负责:
  - 拉住读者
  - 交代场景
  - 补一层结论
  - 给一个主动作

## 必读文件

- `references/工作区读取顺序.md`
- `references/内容决策前置流程.md`
- `references/任务类型矩阵.md`
- `references/输出格式合同.md`
- `references/产物落盘与回写规则.md`
- `references/平台路由规则.md`
- `references/发布与暂存规则.md`
- `references/公众号写作规则.md`
- `references/公众号组件模板.md`
- `references/小红书写作规则.md`
- `references/抖音脚本规则.md`

## 输出要求

除非用户明确只要最终稿, 否则默认同时输出:
1. 内容决策卡
2. 平台成稿
3. 本地落盘文件

## 合格标准

如果输出合格, 应满足:
- 看得出符合账号定位
- 看得出平台差异
- 有清晰主 CTA
- 有自然承接动作
- 本地文件结构完整
- 小红书成品明显以图文为主
- 没有隐式进入发布流程
