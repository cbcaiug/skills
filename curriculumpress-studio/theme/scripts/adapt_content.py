#!/usr/bin/env python3
"""Adapt legacy v1 BioPress content JSON to the v2 nested-panel schema.

Usage:
  python3 adapt_content.py --input v1.json --output v2.json [--images-dir DIR]

Transformations:
  * `callout` blocks become `panel` blocks with explicit nested `blocks`;
  * body/items become paragraph/list children so the whole component body lives
    inside the shaded panel container;
  * stale absolute image paths are remapped to the nearest local `images/` folder;
  * short panels are marked keep_together by default.
No manuscript text is rewritten, shortened or expanded.
"""
import argparse
import json
from pathlib import Path


def resolve_image(path, base_dir, images_dir):
    candidate = Path(path)
    if candidate.exists():
        return str(candidate)
    name = candidate.name
    search = []
    if images_dir:
        search.append(Path(images_dir) / name)
    search.append(base_dir / "images" / name)
    search.append(base_dir / name)
    for option in search:
        if option.exists():
            return str(option.resolve())
    return str(candidate)


def convert_panel(block):
    kind = block.get("kind", "core_explanation")
    children = []
    if block.get("body"):
        children.append({"type": "paragraph", "text": block["body"]})
    if block.get("items"):
        children.append({"type": "list", "items": block["items"], "ordered": block.get("ordered", False)})
    children.extend(block.get("blocks", []))
    if block.get("url"):
        children.append({
            "type": "link",
            "url": block["url"],
            "link_text": block.get("link_text", "Open resource"),
        })
    return {
        "type": "panel",
        "kind": kind,
        "title": block.get("title", kind.replace("_", " ").title()),
        "keep_together": block.get("keep_together", True),
        "blocks": children,
    }


def adapt(data, base_dir, images_dir):
    adapted = json.loads(json.dumps(data))
    blocks = []
    for block in adapted.get("blocks", []):
        block_type = block.get("type")
        if block_type == "callout":
            blocks.append(convert_panel(block))
        elif block_type == "figure" and block.get("image_path"):
            block["image_path"] = resolve_image(block["image_path"], base_dir, images_dir)
            blocks.append(block)
        elif block_type == "panel":
            for child in block.get("blocks", []):
                if child.get("type") == "figure" and child.get("image_path"):
                    child["image_path"] = resolve_image(child["image_path"], base_dir, images_dir)
            blocks.append(block)
        else:
            blocks.append(block)
    adapted["blocks"] = blocks
    adapted.setdefault("schema", "biopress-content/v2")
    return adapted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--images-dir")
    args = parser.parse_args()
    input_path = Path(args.input).resolve()
    data = json.loads(input_path.read_text(encoding="utf-8"))
    adapted = adapt(data, input_path.parent, args.images_dir)
    Path(args.output).write_text(json.dumps(adapted, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Adapted {args.input} -> {args.output}")


if __name__ == "__main__":
    main()
