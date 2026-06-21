---
name: ark-image-generation
description: Use when Codex needs to generate images with Volcengine Ark Seedream, 豆包 Seedream, 火山方舟文生图, Ark image generation, or Agent Plan image tasks from text prompts, including saving generated images locally, checking request payloads, or troubleshooting Ark image API errors.
---

# Ark Image Generation

Use this skill to generate images with Volcengine Ark Seedream through the bundled Python helper instead of rewriting API calls.

## Workflow

1. Confirm the user wants text-to-image. If they ask for video, use `ark-video-generation` instead.
2. Check credentials. By default, prefer `~/.codex/apis.json` when it contains Ark credentials or Seedream settings. Use `ARK_API_KEY` or `AGENT_API_KEY` as fallback, or pass `--api-key-env` when you want to force a specific environment variable.
3. Run `scripts/ark_image.py` with the prompt, model, size, and output directory.
4. Save generated images immediately when URLs are returned, because result URLs can expire.
5. When a request fails, inspect the JSON error before changing model, endpoint, or prompt.

## Command Patterns

Dry-run without network, useful for smoke tests and payload review:

```powershell
python scripts/ark_image.py generate --prompt "A cute orange cat in watercolor style" --dry-run
```

Generate with the default Seedream text-to-image model:

```powershell
python scripts/ark_image.py generate --prompt "A cheerful sticker mascot, clean white background" --size 1024x1024 --out-dir output
```

Generate from a local Codex API config:

```powershell
python scripts/ark_image.py generate --config "$env:USERPROFILE\.codex\apis.json" --prompt "A cute sticker mascot" --out-dir output
```

Use a specific Ark endpoint/model id:

```powershell
python scripts/ark_image.py generate --model "<your-seedream-endpoint-id>" --prompt "..." --out-dir output
```

Pass provider-specific fields without editing the script:

```powershell
python scripts/ark_image.py generate --prompt "..." --extra-json '{"watermark":false,"seed":1234}' --out-dir output
```

## Operating Rules

- Keep the default base URL at `https://ark.cn-beijing.volces.com/api/v3` unless the user explicitly asks for another endpoint.
- Use `doubao-seedream-3-0-t2i-250415` as the default model, but prefer the user's deployed Seedream endpoint id when they provide one.
- Prefer `seedream-model`, `seedream-url`, and Ark API keys from `~/.codex/apis.json` when that config exists and explicit CLI values were not provided.
- Never print API keys. The helper masks the authorization header in dry-run output.
- Download URL outputs immediately into `--out-dir`.
- If the API schema changes, first try `--extra-json` or `--endpoint` before editing the helper.
- For local project assets, copy final images into the project or requested output folder; do not leave deliverables only in temporary download folders.

## Resources

- `scripts/ark_image.py`: Build requests, submit Ark Seedream image generation, parse common response shapes, and download outputs.
- `references/api-notes.md`: Endpoint assumptions, credential names, model notes, and troubleshooting.

- When generating a batch of social-media covers or diagrams, do not reuse one visual style across every article by default.
- Explicitly vary style instructions across the batch, such as editorial, blueprint, studio-pop, newsroom, mint-grid, or slate-pro directions.
- If the surrounding content workflow defines a fixed style rotation policy, follow that policy instead of letting every prompt collapse to the same look.

