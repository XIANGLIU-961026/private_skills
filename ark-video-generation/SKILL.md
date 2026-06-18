---
name: ark-video-generation
description: Generate videos with Volcengine Ark Agent Plan through the Python SDK. Use when Codex needs to turn a text prompt into a video, generate a video from text plus a reference image URL, poll asynchronous video generation tasks, download finished outputs, or troubleshoot Seedance video generation against https://ark.cn-beijing.volces.com/api/plan/v3.
---

# Ark Video Generation

Use this skill to create and monitor Volcengine Ark video generation tasks instead of rewriting the SDK call each time.

## Workflow

1. Confirm whether the user wants plain text-to-video or text plus one or more reference image URLs.
2. Check that `AGENT_API_KEY` is set. If the SDK import is missing, use the install command in [references/sdk-notes.md](references/sdk-notes.md).
3. Run [scripts/ark_video.py](scripts/ark_video.py) to submit the task.
4. Default to waiting for completion when the user wants an actual video file, not just a task ID.
5. Download the generated URLs immediately when the task succeeds because the result URLs are temporary.

## Command Patterns

Create from text only:

```powershell
python scripts/ark_video.py create --prompt "A red fox runs through a snowy forest while the camera tracks from the side." --duration 5 --ratio adaptive --generate-audio --download-dir output
```

Create from text plus a reference image URL:

```powershell
python scripts/ark_video.py create --prompt "The girl opens her eyes, looks softly at the camera, and the camera slowly pulls back." --image-url "https://ark-project.tos-cn-beijing.volces.com/doc_image/i2v_foxrgirl.png" --generate-audio --download-dir output
```

Check an existing task:

```powershell
python scripts/ark_video.py get --task-id <task_id> --wait --download-dir output
```

## Operating Rules

- Keep the default `base_url` at `https://ark.cn-beijing.volces.com/api/plan/v3` unless the user explicitly asks for another endpoint.
- Use `doubao-seedance-2.0` as the default model because that is the user-provided target call, but allow `--model` overrides.
- Pass image references as remote URLs. This helper does not upload local files for the user.
- When the user only wants code, reuse the helper or lift a minimal snippet from it instead of drafting a fresh SDK example.
- When the task fails, inspect the returned error payload before changing prompt, model, or parameters.

## Resources

- [scripts/ark_video.py](scripts/ark_video.py): Submit tasks, poll status, print JSON, and download outputs.
- [references/sdk-notes.md](references/sdk-notes.md): SDK install notes, task lifecycle notes, and prompt guidance.
