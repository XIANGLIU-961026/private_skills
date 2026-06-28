---
name: content-pipeline
description: Use when the user wants an end-to-end Chinese content workflow for topic selection, article drafting, image planning or generation, WeChat Official Account posts, Xiaohongshu/RedNote posts, cross-platform repurposing, draft staging, or social publishing automation.
---

# Content Pipeline

## Core Rule

Run the full content pipeline as a staged production workflow. Produce platform-native assets first, then use publishing tools only to create or update drafts unless the user explicitly confirms final publication.

## Workflow

1. Clarify the minimum blocking inputs: brand/account positioning, target audience, platform targets, topic source, and whether final output should be draft-only or publish-ready. If the user already gave enough context, proceed with reasonable assumptions.
2. Build an editorial brief: audience pain point, angle, promise, evidence, CTA, risk notes, and platform split.
3. Research topics and examples. Prefer installed Xiaohongshu skills for XHS-native research; use web search for current events, policy changes, product facts, or claims that may have changed.
4. Draft the WeChat article first when the topic needs depth. Use a Markdown source as the canonical long-form article.
5. Repurpose into Xiaohongshu. Do not copy the WeChat article directly; rewrite into hooks, short paragraphs, title options, tags, and card/cover copy.
6. Plan or generate visuals. Define image roles before generation: WeChat cover, WeChat in-article figures, XHS cover, XHS carousel cards, and any screenshots or product photos.
7. Run quality gates before publishing: factual check, platform fit, title strength, CTA clarity, image-text consistency, legal/compliance risk, and final user confirmation if publication is requested.
8. Stage drafts. Use `wechat-push-skill` / `agent-browser` for browser-based draft creation. For WeChat official API or MCP publishing, use it only after credentials, app permissions, and draft target are confirmed.

## Tool Routing

Read `references/tool-routing.md` before choosing integrations for a task. It maps installed skills and external tools to the pipeline stage they should handle.

Read `references/output-contract.md` before delivering final assets or staging a post. It defines the expected files, sections, and platform-specific checks.

## Default Deliverables

For a normal "帮我完成公众号和小红书推文" request, deliver:

- `brief.md`: topic decision, audience, angle, claims, CTA, and risk notes.
- `wechat.md`: polished WeChat Markdown article.
- `xhs.md`: Xiaohongshu title options, body, tags, and card script.
- `image-plan.md`: image list, dimensions/aspect assumptions, prompts, and placement.
- staged drafts in the target platforms when the user asks to push or publish.

If the user asks for "全自动", still stop at draft/preview when the platform action is irreversible, unless the user gives explicit final-publish approval in the current turn.

## Quality Gates

Do not stage content until all checks pass:

- The WeChat article has a clear title, opening hook, scannable sections, evidence, and CTA.
- The Xiaohongshu version has platform-native titles, first-line hook, short paragraphs, tags, and visual-card logic.
- Images match the copy and do not contain unsupported claims, illegible text, or awkward crops.
- Current facts, policies, prices, dates, or tool names are verified with browsing.
- Publishing actions are separated into draft, preview, and final publish.

## Common Mistakes

- Do not treat "send to platform" as permission to click final publish.
- Do not reuse one article unchanged across WeChat and Xiaohongshu.
- Do not choose a tool because it is available; choose it because it owns that stage reliably.
- Do not install or configure MCP servers inside the workflow unless the user asked for setup.
