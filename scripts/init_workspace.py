#!/usr/bin/env python3
"""创建 textbook-drill 的课程带练目录与初始文件。

用法:
    python init_workspace.py <课程名> [--dir <父目录>]

默认父目录为当前工作区下的 "带练"。
已存在的文件不会覆盖，避免误删已有进度。
"""

import argparse
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

# 模板 -> 目标文件
TEMPLATES = {
    "00-范围与进度.md": "00-范围与进度.md",
    "02-错题本.md": "02-错题本.md",
    "03-口径对照.md": "03-口径对照.md",
    "默写卷模板.md": None,  # 复制进 01-默写卷/ 作为格式参考
}


def main() -> int:
    parser = argparse.ArgumentParser(description="创建带练课程目录")
    parser.add_argument("course", help="课程名，例如 概率论与数理统计")
    parser.add_argument("--dir", default="带练", help="父目录，默认 ./带练")
    args = parser.parse_args()

    root = Path(args.dir).expanduser().resolve() / args.course
    quiz_dir = root / "01-默写卷"
    created, skipped = [], []

    for d in (root, quiz_dir):
        if d.exists():
            skipped.append(str(d))
        else:
            d.mkdir(parents=True, exist_ok=True)
            created.append(str(d))

    for src_name, dst_name in TEMPLATES.items():
        src = ASSETS / src_name
        if not src.exists():
            print(f"[warn] 模板缺失: {src}", file=sys.stderr)
            continue
        dst = quiz_dir / "模板-默写卷.md" if dst_name is None else root / dst_name
        if dst.exists():
            skipped.append(str(dst))
            continue
        text = src.read_text(encoding="utf-8")
        if dst_name is not None:
            text = text.replace("<课程名>", args.course)
        dst.write_text(text, encoding="utf-8")
        created.append(str(dst))

    print(f"课程目录: {root}")
    for p in created:
        print(f"  [创建] {p}")
    for p in skipped:
        print(f"  [已存在，跳过] {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())