# Tool Routing

Use this file to choose the right skill or external tool for each stage of the Chinese content pipeline.

## Installed Skills

| Stage | Preferred skill/tool | Use for | Notes |
|---|---|---|---|
| Overall orchestration | `content-pipeline` | End-to-end brief, writing, image plan, and staging | This skill owns sequencing and quality gates. |
| Social publishing | `social-push` | Browser-based draft staging for Xiaohongshu, WeChat, X/Twitter, Zhihu, Weibo, Juejin | Default to draft/staging only. Never click final publish unless explicitly confirmed. |
| Browser automation | `agent-browser` | Opening pages, filling editors, taking screenshots, verifying draft state | Prefer visible browser and existing login state when publishing. |
| XHS MCP setup | `setup-xhs-mcp` | Installing/configuring Xiaohongshu MCP support | Use only when user asks to set up MCP or XHS MCP tools are missing. |
| XHS login | `xhs-login` | Login/session guidance for XHS MCP | Use before XHS MCP research/publishing if auth is missing. |
| XHS research | `xhs-search`, `xhs-explore`, `xhs-profile` | Searching notes, exploring trends, understanding accounts | Good for topic research and competitive analysis. |
| XHS planning | `xhs-content-plan` | Turning XHS research into content plans | Use for XHS-native angle and post structure. |
| XHS posting | `post-to-xhs` or `social-push` | Drafting or publishing XHS content | Prefer `social-push` for visible browser draft safety unless MCP route is explicitly configured. |
| Strategy | `social-media-context-sms`, `content-strategy-sms`, `platform-strategy-sms` | Brand context, audience, content pillars, platform strategy | These are English-oriented but useful for structure. Localize output to Chinese. |
| Calendar | `content-calendar-sms` | Publishing cadence and topic calendar | Use when user asks for a schedule or batch plan. |
| Hooks and post writing | `hook-writer-sms`, `post-writer-sms`, `caption-writer-sms`, `carousel-writer-sms` | Hooks, short posts, captions, carousel scripts | Adapt style to WeChat/XHS Chinese conventions. |
| Repurposing | `content-repurposer-sms` | Turning WeChat article into XHS version or vice versa | Always rewrite, do not merely shorten. |
| Analysis | `content-pattern-analyzer-sms`, `performance-analyzer-sms`, `optimization-advisor-sms`, `audience-growth-tracker-sms` | Post-performance review and iteration | Use when metrics or prior posts are available. |

## External Tools To Evaluate Before Setup

These are not installed as Codex skills by default.

| Tool | Role | When to consider |
|---|---|---|
| `doocs/md` | WeChat Markdown editor and formatting | Use when the user wants polished WeChat HTML/formatting or a local Markdown editor flow. |
| `wenyan-mcp` | Markdown formatting and WeChat publishing MCP | Use when the user wants MCP-based WeChat drafts and has credentials/permissions ready. |
| `xiaohongshu-mcp` | XHS data/search MCP | Use when deeper XHS data access is needed beyond browser research. |
| `Agent-Reach` | Broad web and social content access | Use for multi-platform research, not as the publishing layer. |

## Publishing Policy

Treat every platform action as one of three states:

1. Draft: safe default. Create or update draft content.
2. Preview: allowed after draft content is verified.
3. Final publish: requires explicit confirmation in the current turn and a final content summary.

When a platform has no reliable API path, use `social-push` with visible browser automation and verify the final page state with `agent-browser snapshot -i`.
