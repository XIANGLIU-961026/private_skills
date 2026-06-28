---
name: video-gen
description: 当需要把 article-write 生成的中文母稿，改造成可本地交付的短视频稿包时使用。默认承接土豆崽 IP，封面图与分镜静帧统一通过 potato-illustrations 组织生成，分镜视频统一通过 ark-video-generation 生成，再合成长视频发布包。
---

# 短视频稿包生成

## 核心目的

这个 skill 承接 `article-write` 产出的中文母稿，专门在本地生成一套可继续出图、出分镜视频、合成长视频的短视频稿包。

它不是只写一个口播稿，也不是只写一个分镜表。

它负责本地完整交付：

- 吸引眼球的封面方案
- 改编后的短视频故事线
- 逐镜头分镜脚本
- 每个分镜的图片说明与图片 prompt
- 每个分镜的 Ark 视频 prompt
- 合成顺序与发布文案
- 审核标准与审核报告

完成定义：

- 只生成 Markdown，不算完成。
- 必须把母稿拆成可执行分镜。
- 必须给出封面图和每个分镜静帧的 `potato-illustrations` 执行说明。
- 必须给出每个分镜短视频的 `ark-video-generation` 执行说明。
- 必须给出最终合成长视频的顺序与交付结构。

## 强制参考关系

开始前按顺序读取：

1. `article-write`
2. `potato-illustrations`
3. `wechat-gen`
4. `redbook-gen`
5. `ark-video-generation`

再读取本 skill 内部文件：

- `references/workflow.md`
- `references/output-spec.md`
- `references/review-standard.md`
- `examples/testcase-20260701.md`

其中：

- `article-write` 负责母稿
- `potato-illustrations` 负责封面图和分镜静帧图
- `ark-video-generation` 负责把每个分镜提示词生成短视频
- `wechat-gen` 和 `redbook-gen` 负责借鉴标题、封面、审核和本地稿包结构组织方式

## 硬边界

### 图片边界

- 所有封面图、分镜静帧图、剧情图，唯一图片入口都是 `potato-illustrations`
- 不允许在 `video-gen` 内直接调用 `ark-image-generation`
- 不允许写任何“如果需要图片就直接调 ark-image-generation”的 fallback
- `potato-illustrations` 内部如何生图是它自己的实现，`video-gen` 不接管

### 视频边界

- 所有分镜短视频，唯一视频入口都是 `ark-video-generation`
- 不允许用别的视频工具替代 `ark-video-generation`
- 不允许在没有逐镜头 prompt 的情况下直接糊一个总 prompt 去出整条视频

### 内容边界

- 不能违规
- 不能侵权
- 不能复刻现有影视、动漫、游戏角色或镜头
- 不能把用户母稿硬塞成课件
- 不能让视频变成“字幕念稿”

## 输入要求

标准输入优先读取：

1. `06_运营中心/<年份>/<YYYY-MM>/文章总览/<YYYY-MM-DD>/` 下的母稿
2. 同目录的 `写作说明.md`
3. 同目录的 `选题结论.md`

硬规则：

- 没有 `文章总览` 母稿，不能生成正式视频稿包
- 只有选题、标题、大纲，不等于母稿
- 如果用户只给主题，必须先用 `article-write` 生成母稿

## 标准输出目录

```text
06_运营中心/<年份>/<YYYY-MM>/视频/<YYYY-MM-DD>/<YYYYMMDD_视频_<短标题>/
```

必须包含：

```text
封面方案.md
故事线改编.md
分镜脚本.md
分镜执行清单.md
发布文案.md
审核报告.md
合成说明.md
metadata.json
prompts/
video_prompts/
images/
videos/
```

说明：

- `prompts/` 放交给 `potato-illustrations` 的封面和静帧提示说明
- `video_prompts/` 放交给 `ark-video-generation` 的逐镜头视频 prompt
- `images/` 放封面图和分镜静帧正式图
- `videos/` 放逐镜头短视频和最终合成视频

## 工作流程

### 1. 读母稿

先提炼：

- 一句话核心判断
- 最强痛点
- 最适合开头 3 秒抓人的冲突
- 最适合改成故事推进的主线
- 哪些段落必须保留
- 哪些长解释必须删掉

视频不是把文章朗读一遍。

要把长文改成：

- 开头钩子
- 冲突升级
- 判断落点
- 方法收束

### 2. 改成故事线

必须先输出一版适合短视频的故事线。

要求：

- 开头 3 秒必须有冲突
- 中间不能只是并列观点堆砌
- 要有“发现问题 -> 看清原因 -> 给出判断 -> 给出动作”的推进
- 如母稿太书面，要整体改写成更口语、更能口播、更能镜头化的版本

### 3. 拆分镜

默认一条短视频拆成 6 到 8 个分镜。

每个分镜都必须写清：

- 镜头编号
- 镜头时长
- 镜头作用
- 画面场景
- 角色动作
- 角色表情
- 镜头运动
- 画面中的关键道具
- 屏幕短文案
- 口播内容
- 音效或节奏建议
- 静帧图用途
- 分镜视频用途

### 4. 做封面图与静帧图

封面图必须单独设计，不能拿第一个分镜截图冒充封面。

要求：

- 封面必须吸引眼球
- 封面主标题必须醒目
- 标题文字建议本地叠加
- 底图与角色由 `potato-illustrations` 负责
- 分镜静帧图也统一通过 `potato-illustrations`

`video-gen` 只负责：

- 告诉 `potato-illustrations` 这一页图想表达什么
- 告诉它土豆崽要做什么
- 告诉它比例、构图、留白、中文短文案和审核要点

### 5. 做分镜短视频

每个分镜都要单独生成 `ark-video-generation` prompt。

要求：

- 一镜一 prompt
- 明确角色动作
- 明确镜头运动
- 明确节奏和时长
- 明确不能漂角色
- 明确不要出现额外角色和多余文字

### 6. 合成长视频

要给出：

- 分镜顺序
- 建议转场
- 建议总时长
- 封面使用方式
- 开头和结尾是否加停顿
- 最终输出文件命名建议

### 7. 审核

完成后必须按 `references/review-standard.md` 生成 `审核报告.md`。

结论只能是：

- `通过`
- `打回重改`
- `静态通过，视频待生成`
- `视频已生成，待终剪复检`

## 一票否决

出现任一项，直接打回：

- 没有母稿就开始生成正式视频稿包
- 没读 `potato-illustrations` 就开始写图片方案
- 在 `video-gen` 内直接调用或指挥 `ark-image-generation`
- 不走 `ark-video-generation` 就写成“已可生成视频”
- 封面没有单独方案
- 分镜没有逐镜头场景细节
- 只有口播稿，没有镜头脚本
- 只有总 prompt，没有逐镜头 prompt
- 土豆崽只是装饰，不是画面主角
- 角色漂移明显
- 文案像 AI 课件
- 文字乱码
- 违规、侵权、影射现有知名 IP

## 防乱码规则

本 skill 全部中文文档固定使用 UTF-8。

1. 所有 `.md`、`.json`、`.txt` 统一使用 UTF-8 保存
2. 中文长文不要在终端里拼接写入
3. 出现乱码时整文件重写，不在乱码文本上局部修补
4. 图片上的中文标题与短文案优先本地叠字
5. 本地叠字文本源必须来自 UTF-8 文件

## 自带测试

测试用例见 `examples/testcase-20260701.md`。

修改本 skill 后，至少检查：

- 能否从母稿提炼故事线
- 能否拆出 6 到 8 个分镜
- 能否为每个分镜生成静帧 prompt
- 能否为每个分镜生成 Ark 视频 prompt
- 能否输出审核报告

