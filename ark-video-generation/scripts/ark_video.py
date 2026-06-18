#!/usr/bin/env python3
"""Submit and monitor Volcengine Ark video generation tasks."""

import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path


DEFAULT_BASE_URL = "https://ark.cn-beijing.volces.com/api/plan/v3"
DEFAULT_MODEL = "doubao-seedance-2.0"
DEFAULT_RATIO = "adaptive"
FINAL_STATUSES = {"succeeded", "failed", "cancelled"}


def configure_stdout():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


def add_bool_flag(parser, name, default, enable_help, disable_help):
    dest = name.replace("-", "_")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(f"--{name}", dest=dest, action="store_true", help=enable_help)
    group.add_argument(f"--no-{name}", dest=dest, action="store_false", help=disable_help)
    parser.set_defaults(**{dest: default})


def build_parser():
    parser = argparse.ArgumentParser(
        description="Create and query Volcengine Ark video generation tasks."
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help="Ark Agent Plan base URL.",
    )
    parser.add_argument(
        "--api-key-env",
        default="AGENT_API_KEY",
        help="Environment variable that stores the Ark Agent Plan API key.",
    )

    subparsers = parser.add_subparsers(dest="command")
    subparsers.required = True

    create_parser = subparsers.add_parser("create", help="Create a new video generation task.")
    create_parser.add_argument("--prompt", required=True, help="Text prompt for video generation.")
    create_parser.add_argument(
        "--image-url",
        action="append",
        default=[],
        help="Optional reference image URL. Repeat the flag for multiple images.",
    )
    create_parser.add_argument("--model", default=DEFAULT_MODEL, help="Model name.")
    create_parser.add_argument(
        "--duration",
        type=int,
        default=5,
        help="Video duration in seconds.",
    )
    create_parser.add_argument(
        "--ratio",
        default=DEFAULT_RATIO,
        help="Aspect ratio, for example adaptive, 16:9, 9:16, or 1:1.",
    )
    add_bool_flag(
        create_parser,
        "generate-audio",
        default=True,
        enable_help="Generate audio with the video.",
        disable_help="Disable audio generation.",
    )
    add_bool_flag(
        create_parser,
        "watermark",
        default=False,
        enable_help="Enable watermarking.",
        disable_help="Disable watermarking.",
    )
    add_bool_flag(
        create_parser,
        "return-last-frame",
        default=False,
        enable_help="Request the last frame URL when the API supports it.",
        disable_help="Do not request the last frame URL.",
    )
    add_bool_flag(
        create_parser,
        "wait",
        default=True,
        enable_help="Wait for task completion after submission.",
        disable_help="Return immediately after task creation.",
    )
    create_parser.add_argument(
        "--poll-interval",
        type=float,
        default=5.0,
        help="Polling interval in seconds while waiting for completion.",
    )
    create_parser.add_argument(
        "--timeout",
        type=float,
        default=900.0,
        help="Maximum wait time in seconds.",
    )
    create_parser.add_argument(
        "--download-dir",
        type=Path,
        help="Directory used to save generated outputs when the task succeeds.",
    )

    get_parser = subparsers.add_parser("get", help="Query an existing video generation task.")
    get_parser.add_argument("--task-id", required=True, help="Task identifier returned by create.")
    add_bool_flag(
        get_parser,
        "wait",
        default=False,
        enable_help="Keep polling until the task reaches a final status.",
        disable_help="Fetch the task only once.",
    )
    get_parser.add_argument(
        "--poll-interval",
        type=float,
        default=5.0,
        help="Polling interval in seconds while waiting for completion.",
    )
    get_parser.add_argument(
        "--timeout",
        type=float,
        default=900.0,
        help="Maximum wait time in seconds.",
    )
    get_parser.add_argument(
        "--download-dir",
        type=Path,
        help="Directory used to save generated outputs when the task succeeds.",
    )

    return parser


def build_client(base_url, api_key_env):
    try:
        from volcenginesdkarkruntime import Ark
    except ImportError as exc:
        raise SystemExit(
            "Missing dependency 'volcenginesdkarkruntime'. "
            "Install it with: pip install 'volcengine-python-sdk [ark]'"
        ) from exc

    api_key = os.environ.get(api_key_env)
    if not api_key:
        raise SystemExit(
            f"Environment variable {api_key_env} is not set. "
            "Export the Ark Agent Plan API key before running this script."
        )

    return Ark(base_url=base_url, api_key=api_key)


def build_content(prompt, image_urls):
    content = [{"type": "text", "text": prompt}]
    for url in image_urls:
        content.append({"type": "image_url", "image_url": {"url": url}})
    return content


def to_jsonable(value):
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, dict):
        return {key: to_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(item) for item in value]
    for method_name in ("model_dump", "to_dict", "dict"):
        method = getattr(value, method_name, None)
        if callable(method):
            try:
                return to_jsonable(method())
            except TypeError:
                continue
    if hasattr(value, "__dict__"):
        return {
            key: to_jsonable(item)
            for key, item in vars(value).items()
            if not key.startswith("_")
        }
    return str(value)


def print_json(value):
    print(json.dumps(to_jsonable(value), ensure_ascii=False, indent=2))


def get_task_id(task):
    task_id = getattr(task, "id", None)
    if task_id:
        return task_id
    data = to_jsonable(task)
    if isinstance(data, dict):
        return data.get("id")
    return None


def get_status(task):
    status = getattr(task, "status", None)
    if status:
        return status
    data = to_jsonable(task)
    if isinstance(data, dict):
        return data.get("status")
    return None


def get_error_payload(task):
    data = to_jsonable(task)
    if isinstance(data, dict):
        return data.get("error")
    return None


def fetch_task(client, task_id):
    return client.content_generation.tasks.get(task_id=task_id)


def wait_for_task(client, task_id, poll_interval, timeout):
    start = time.time()
    last_status = None

    while True:
        task = fetch_task(client, task_id)
        status = get_status(task) or "unknown"

        if status != last_status:
            print(f"[status] {status}", file=sys.stderr)
            last_status = status

        if status in FINAL_STATUSES:
            return task

        if time.time() - start > timeout:
            raise TimeoutError(
                f"Timed out after {timeout} seconds while waiting for task {task_id}."
            )

        time.sleep(poll_interval)


def extract_output_urls(task):
    data = to_jsonable(task)
    content = data.get("content") if isinstance(data, dict) else None
    if not isinstance(content, dict):
        return {}

    urls = {}
    for key in ("video_url", "last_frame_url", "file_url"):
        value = content.get(key)
        if value:
            urls[key] = value
    return urls


def guess_suffix(url, default_suffix):
    parsed = urllib.parse.urlparse(url)
    suffix = Path(parsed.path).suffix
    if suffix:
        return suffix
    return default_suffix


def download_file(url, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url) as response:
        destination.write_bytes(response.read())


def download_outputs(task, output_dir):
    task_id = get_task_id(task) or "task"
    urls = extract_output_urls(task)
    if not urls:
        return []

    output_dir.mkdir(parents=True, exist_ok=True)
    downloads = []

    video_url = urls.get("video_url")
    if video_url:
        target = output_dir / f"{task_id}-video{guess_suffix(video_url, '.mp4')}"
        download_file(video_url, target)
        downloads.append(str(target))

    last_frame_url = urls.get("last_frame_url")
    if last_frame_url:
        target = output_dir / f"{task_id}-last-frame{guess_suffix(last_frame_url, '.png')}"
        download_file(last_frame_url, target)
        downloads.append(str(target))

    file_url = urls.get("file_url")
    if file_url and file_url not in {video_url, last_frame_url}:
        target = output_dir / f"{task_id}-file{guess_suffix(file_url, '.bin')}"
        download_file(file_url, target)
        downloads.append(str(target))

    return downloads


def handle_create(args):
    client = build_client(args.base_url, args.api_key_env)
    task = client.content_generation.tasks.create(
        model=args.model,
        content=build_content(args.prompt, args.image_url),
        generate_audio=args.generate_audio,
        ratio=args.ratio,
        duration=args.duration,
        watermark=args.watermark,
        return_last_frame=args.return_last_frame,
    )

    task_id = get_task_id(task)
    if not task_id:
        raise SystemExit("The create response did not contain a task ID.")

    print(f"[created] {task_id}", file=sys.stderr)

    if not args.wait:
        print_json(task)
        return 0

    final_task = wait_for_task(
        client,
        task_id=task_id,
        poll_interval=args.poll_interval,
        timeout=args.timeout,
    )
    print_json(final_task)

    status = get_status(final_task)
    if status == "succeeded" and args.download_dir:
        downloads = download_outputs(final_task, args.download_dir)
        for item in downloads:
            print(f"[downloaded] {item}", file=sys.stderr)
        return 0

    if status != "succeeded":
        error_payload = get_error_payload(final_task)
        if error_payload:
            print(f"[error] {json.dumps(error_payload, ensure_ascii=False)}", file=sys.stderr)
        return 1

    return 0


def handle_get(args):
    client = build_client(args.base_url, args.api_key_env)
    if args.wait:
        task = wait_for_task(
            client,
            task_id=args.task_id,
            poll_interval=args.poll_interval,
            timeout=args.timeout,
        )
    else:
        task = fetch_task(client, args.task_id)

    print_json(task)

    status = get_status(task)
    if status == "succeeded" and args.download_dir:
        downloads = download_outputs(task, args.download_dir)
        for item in downloads:
            print(f"[downloaded] {item}", file=sys.stderr)
        return 0

    if status in {"failed", "cancelled"}:
        error_payload = get_error_payload(task)
        if error_payload:
            print(f"[error] {json.dumps(error_payload, ensure_ascii=False)}", file=sys.stderr)
        return 1

    return 0


def main():
    configure_stdout()
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "create":
            return handle_create(args)
        if args.command == "get":
            return handle_get(args)
    except TimeoutError as exc:
        print(f"[timeout] {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("[cancelled] Interrupted by user.", file=sys.stderr)
        return 130

    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
