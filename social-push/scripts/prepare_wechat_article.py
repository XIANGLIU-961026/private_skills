#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path


MAJOR_HEADING_RE = re.compile(r"^[一二三四五六七八九十]+、")
PROMPT_HEADING_RE = re.compile(r".{1,18}：$")
IMAGE_MARKER_RE = re.compile(r"^【配图：(.+?)】$")
NUMBERED_RE = re.compile(r"^\d+\.\s*(.+)$")
BULLET_RE = re.compile(r"^[-•]\s*(.+)$")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def find_images(images_dir: Path):
    if not images_dir.exists():
        return {}
    result = {}
    for p in sorted(images_dir.iterdir()):
        if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            result[p.name] = str(p)
    return result


def is_heading(text: str) -> bool:
    return bool(MAJOR_HEADING_RE.match(text) or PROMPT_HEADING_RE.fullmatch(text))


def normalize_paragraph(lines):
    text = "".join(part.strip() for part in lines if part.strip())
    return text.strip()


def build_payload(folder: Path):
    body_path = folder / "草稿箱正文.txt"
    if not body_path.exists():
        raise SystemExit(f"missing file: {body_path}")

    raw = read_text(body_path).replace("\r\n", "\n")
    lines = [line.rstrip() for line in raw.split("\n")]
    while lines and not lines[0].strip():
        lines.pop(0)
    if not lines:
        raise SystemExit("empty article body")

    title = lines[0].strip().lstrip("\\ufeff")
    images = find_images(folder / "images")
    cover = None
    for name, path in images.items():
        if "公众号封面" in name:
            cover = path
            break
    if cover is None and images:
        cover = next(iter(images.values()))

    blocks = []
    paragraph_buffer = []
    seen_title = False

    def flush_paragraph():
        nonlocal paragraph_buffer
        text = normalize_paragraph(paragraph_buffer)
        if text:
            blocks.append({"type": "paragraph", "text": text})
        paragraph_buffer = []

    for line in lines[1:]:
        stripped = line.strip()
        if not stripped:
            flush_paragraph()
            continue
        if stripped == title and not seen_title:
            seen_title = True
            continue

        image_match = IMAGE_MARKER_RE.fullmatch(stripped)
        if image_match:
            flush_paragraph()
            image_name = image_match.group(1)
            image_path = images.get(image_name)
            if image_path:
                blocks.append({"type": "image", "name": image_name, "path": image_path})
            continue

        if is_heading(stripped):
            flush_paragraph()
            blocks.append({"type": "heading", "text": stripped})
            continue

        if NUMBERED_RE.match(stripped):
            flush_paragraph()
            blocks.append({"type": "paragraph", "text": stripped})
            continue

        bullet_match = BULLET_RE.match(stripped)
        if bullet_match:
            flush_paragraph()
            blocks.append({"type": "paragraph", "text": f"• {bullet_match.group(1)}"})
            continue

        paragraph_buffer.append(stripped)

    flush_paragraph()

    return {
        "title": title,
        "cover_path": cover,
        "blocks": blocks,
        "image_map": images,
    }


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    parser = argparse.ArgumentParser()
    parser.add_argument("folder")
    args = parser.parse_args()
    folder = Path(args.folder)
    payload = build_payload(folder)
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

