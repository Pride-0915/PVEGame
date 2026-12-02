#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
扫描 Unity 项目的 C# 脚本，为 Obsidian Vault 生成「脚本笔记骨架」。

原则（与 AGENTS.md 一致）：
  * 只生成骨架和候选链接，绝不把 .cs 全文复制进笔记
  * 「一句话职责」「我还没搞懂的地方」留空，由你自己写
  * 已存在的 .md 一律跳过，不覆盖你手写的内容

用法：
  python scan_scripts.py --project "D:/MyGame" --vault "D:/MyGame/Knowledge"
  python scan_scripts.py --project "D:/MyGame" --dry-run
  python scan_scripts.py --project "D:/MyGame" --scripts "Assets/Scripts/Player"
"""

import argparse
import os
import re
import sys
from datetime import date
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

LIFECYCLE = [
    "Awake", "OnEnable", "Start", "FixedUpdate", "Update", "LateUpdate",
    "OnDisable", "OnDestroy", "OnTriggerEnter", "OnTriggerEnter2D",
    "OnCollisionEnter", "OnCollisionEnter2D", "OnAnimatorMove", "OnValidate",
]

TYPE_RE = re.compile(r"\b(?:class|interface|struct|enum)\s+(\w+)")
BASE_RE = re.compile(r"\bclass\s+\w+\s*:\s*([^\{]+)")
NS_RE = re.compile(r"\bnamespace\s+([\w\.]+)")
USING_RE = re.compile(r"^\s*using\s+([\w\.]+)\s*;", re.M)
METHOD_RE = re.compile(
    r"^\s*(?:\[[^\]]*\]\s*)*(?:public|private|protected|internal)\s+"
    r"(?:(?:static|async|override|virtual|sealed|abstract|partial)\s+)*"
    r".*?\b(\w+)\s*\([^;]*?\)\s*(?:\{|=>|$)",
    re.M,
)
# Unity 回调常省略访问修饰符，例如 `void Update() { ... }`
PLAIN_METHOD_RE = re.compile(
    r"^\s*(?:void|IEnumerator|int|float|bool|string|double)\s+(\w+)\s*\([^;]*?\)\s*\{",
    re.M,
)
SERIALIZE_RE = re.compile(r"\[SerializeField\][\s\S]{0,300}?\b(\w+)\s+(\w+)\s*(?:=|;)")


def strip_comments(text: str) -> str:
    text = re.sub(r"/\*[\s\S]*?\*/", "", text)
    text = re.sub(r"//[^\n]*", "", text)
    return text


def parse_cs(path: Path):
    raw = path.read_text(encoding="utf-8", errors="ignore")
    code = strip_comments(raw)

    m = TYPE_RE.search(code)
    if not m:
        return None
    class_name = m.group(1)

    base_m = BASE_RE.search(code)
    base = " ".join(base_m.group(1).split()) if base_m else "（未继承）"
    ns_m = NS_RE.search(code)
    namespace = ns_m.group(1) if ns_m else ""

    methods = []
    for name in list(METHOD_RE.findall(code)) + list(PLAIN_METHOD_RE.findall(code)):
        if name == class_name:          # 构造函数不算业务方法
            continue
        if name in {"if", "for", "while", "switch", "catch"}:
            continue
        if name not in methods:
            methods.append(name)

    lifecycle_hits = [x for x in LIFECYCLE if re.search(r"\b" + x + r"\s*\(", code)]
    serialized = [f"{t} {n}" for t, n in SERIALIZE_RE.findall(code)]

    return {
        "class": class_name,
        "base": base,
        "namespace": namespace,
        "usings": USING_RE.findall(code),
        "methods": methods[:20],
        "lifecycle": lifecycle_hits,
        "serialized": serialized[:10],
        "code": code,
        "path": path,
    }


def build_note(info, vault: Path, today: str, all_classes):
    rel = os.path.relpath(info["path"], vault).replace(os.sep, "/")
    name = info["class"]

    candidates = []
    for other in all_classes:
        if other == name:
            continue
        if re.search(r"\b" + re.escape(other) + r"\b", info["code"]):
            candidates.append(other)

    lines = []
    lines.append("---")
    lines.append("type: script")
    lines.append(f'title: "脚本 · {name}"')
    lines.append(f'code_path: {rel}')
    lines.append(f'class: {name}')
    lines.append(f'base: {info["base"]}')
    lines.append(f'namespace: {info["namespace"] or ""}')
    lines.append("tags: [unity, 脚本]")
    lines.append("status: 待补讲解")
    lines.append(f"created: {today}")
    lines.append(f"modified: {today}")
    lines.append("---")
    lines.append("")
    lines.append(f"# 脚本 · {name}")
    lines.append("")
    lines.append("> **一句话职责**（自己写，写不出来就说明还没读懂）：")
    lines.append("")
    lines.append("## 自动摘要（脚本生成，仅供核对）")
    lines.append("")
    lines.append(f"- 代码位置：`{rel}`")
    lines.append(f"- 继承 / 接口：`{info['base']}`")
    lines.append(f"- 命名空间：`{info['namespace'] or '无'}`")
    if info["usings"]:
        lines.append(f"- 引用：`{', '.join(info['usings'][:8])}`")
    if info["methods"]:
        lines.append(f"- 方法清单：`{', '.join(info['methods'])}`")
    if info["serialized"]:
        lines.append(f"- 序列化字段：`{', '.join(info['serialized'])}`")
    lines.append("")
    lines.append("> 要看实现回 VS Code 按文件名跳转。本库不存代码副本。")
    lines.append("")
    lines.append("## 生命周期落点 → [[概念 · Unity 生命周期执行顺序]]")
    lines.append("")
    lines.append("| 阶段 | 这个类做了什么 | 为什么放在这里 |")
    lines.append("|---|---|---|")
    for hook in (info["lifecycle"] or ["（源码中未命中常见回调，请核对）"]):
        lines.append(f"| `{hook}` |  |  |")
    lines.append("")
    lines.append("## 执行链（按真实运行时顺序，别按文件顺序）")
    lines.append("")
    lines.append("1. ← 待补：谁触发、产出什么数据、交给谁")
    lines.append("")
    lines.append("## 它调用了谁（候选，由源码中出现的类名推测，请核对）")
    lines.append("")
    if candidates:
        for c in candidates:
            lines.append(f"- [[脚本 · {c}]] —— ")
    else:
        lines.append("- （未发现明显的同类引用）")
    lines.append("")
    lines.append("## 谁调用了它")
    lines.append("")
    lines.append("> 不用手写。打开右侧「反向链接」面板，别的笔记链到本篇的地方会自动列出。")
    lines.append("")
    lines.append("## 用到的知识点")
    lines.append("")
    if info["lifecycle"]:
        lines.append("- [[概念 · Unity 生命周期执行顺序]] —— 决定了初始化和每帧逻辑放在哪")
    lines.append("- [[概念 · ]] —— ")
    lines.append("")
    lines.append("## 我还没搞懂的地方")
    lines.append("")
    lines.append("- [ ] ")
    lines.append("")
    lines.append("## 改动记录")
    lines.append("")
    lines.append(f"- {today} 由 scan_scripts.py 生成骨架")
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Unity C# → Obsidian 脚本笔记骨架")
    ap.add_argument("--project", required=True, help="Unity 项目根目录")
    ap.add_argument("--vault", default=None, help="Obsidian Vault 目录，默认 <project>/Knowledge")
    ap.add_argument("--scripts", default="Assets/Scripts", help="相对项目根的脚本目录")
    ap.add_argument("--dry-run", action="store_true", help="只打印将要生成的笔记，不写文件")
    args = ap.parse_args()

    project = Path(args.project).expanduser().resolve()
    vault = Path(args.vault).expanduser().resolve() if args.vault else project / "Knowledge"
    scripts_dir = (project / args.scripts).resolve()

    if not scripts_dir.is_dir():
        print(f"[错误] 找不到脚本目录：{scripts_dir}")
        return 1

    output_dir = vault / "10_Scripts"
    cs_files = sorted(scripts_dir.rglob("*.cs"))
    if not cs_files:
        print(f"[提示] {scripts_dir} 下没有 .cs 文件")
        return 0

    parsed = []
    for f in cs_files:
        info = parse_cs(f)
        if info:
            parsed.append(info)
        else:
            print(f"  [跳过] 未识别类型声明：{f.name}")

    all_classes = [p["class"] for p in parsed]
    today = date.today().isoformat()

    created, skipped = [], []
    for info in parsed:
        safe = re.sub(r'[\\/:*?"<>|]', "_", info["class"])
        target = output_dir / f"脚本 · {safe}.md"
        if target.exists():
            skipped.append(target.name)
            continue
        content = build_note(info, vault, today, all_classes)
        if args.dry_run:
            print(f"  [预览] {target.name}  ←  {info['path'].name}")
            created.append(target.name)
        else:
            output_dir.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            created.append(target.name)

    print("")
    print(f"扫描 .cs 文件：{len(cs_files)}，识别出类型：{len(parsed)}")
    print(f"{'预览' if args.dry_run else '生成'}骨架：{len(created)}，跳过（已存在）：{len(skipped)}")
    if vault:
        print(f"Vault：{vault}")
    print("提醒：骨架的 status 都是「待补讲解」，职责和疑问请自己写；讲解别交给 AI 代写。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
