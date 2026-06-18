# SDK Notes

## Confirmed defaults

- Base URL for this skill: `https://ark.cn-beijing.volces.com/api/plan/v3`
- Environment variable: `AGENT_API_KEY`
- Task creation method: `client.content_generation.tasks.create(...)`
- Task query method: `client.content_generation.tasks.get(task_id=...)`
- Task result fields: `content.video_url`, `content.last_frame_url`, and `content.file_url`

## Install

- The official Ark SDK docs require Python 3.7 or newer.
- Install with `pip install 'volcengine-python-sdk [ark]'`.
- If direct PyPI access is slow in mainland China, use `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple volcengine-python-sdk`.
- On Windows, if wheel build fails, use `uv pip install volcengine-python-sdk [ark]`.

## Task lifecycle

- Video generation is asynchronous. Treat `create` as task submission, then poll until the status becomes `succeeded`, `failed`, or `cancelled`.
- The official task query docs only support querying tasks from the last 7 days.
- The official task query docs state that generated video URLs expire after 24 hours, so download or copy them promptly.

## Prompting guidance

- Put the subject, action, motion, and camera movement in the prompt. This model responds better to explicit temporal direction than static visual description alone.
- If an `image_url` is present, use the prompt to describe motion and scene progression instead of repeating every visible detail from the image.
- Start with a short duration and a single clear camera move when testing a new prompt.
