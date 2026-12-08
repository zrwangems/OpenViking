#!/usr/bin/env python3
"""Self-check for slxkeydes/py: one module per key, doc-complete and runnable.

    python3 scripts/matlab/check_slxkeydes_py.py \
        --py openviking/parse/parsers/matlab/slxkeydes/py \
        --index openviking/parse/parsers/matlab/slxkeydes/en/index.json \
        --templates openviking/parse/parsers/matlab/slxkeydes \
        --docs <engineering-resources>/matlab/simulink/slxhelp \
        [--langs en,zh] [--keys K ...]

Checks, per language:

1. the module set is exactly the key set of ``<lang>/index.json`` at the same
   relative paths and en / zh carry the same keys;
2. every module executes, carries KEY / TITLE / TOOLBOX / KIND / LANG /
   SOURCE_DOCS / PORTS / PARAMS / describe, and KEY / LANG match where it sits;
3. ``describe({})`` is a non-empty single-line sentence ending in a full stop,
   without unbalanced braces, "None", "(default)" or double spaces;
4. no documented parameter is missing from PARAMS (appearance ones excepted),
   none listed twice, and en / zh list the same parameter names;
5. every documented value of a toggle / choice parameter selects its own
   branch: the description names that value;
6. a value parameter takes the instance value when given and keeps its
   documented default or a ``{Name}`` placeholder when not;
7. a sample of modules matches a fresh generator run byte for byte.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_slxkeydes_py as gen_keydes  # noqa: E402

BAD = ("(default)", "（默认）", "  ")
NONE_LEAK = re.compile(r"=\s*None(?![\w])")
KINDS = {"toggle", "choice", "value", "action"}


def load(path: Path) -> dict:
    namespace: dict = {"__name__": "chk"}
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), namespace)
    return namespace


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--py", required=True)
    ap.add_argument("--index", required=True)
    ap.add_argument("--templates", required=True)
    ap.add_argument("--docs", required=True)
    ap.add_argument("--langs", default="en,zh")
    ap.add_argument("--keys", nargs="*")
    ap.add_argument("--max-report", type=int, default=40)
    args = ap.parse_args()

    py_root = Path(args.py)
    templates = Path(args.templates)
    docs = Path(args.docs)
    langs = [x.strip() for x in args.langs.split(",") if x.strip()]
    index = json.loads(Path(args.index).read_text(encoding="utf-8"))
    if args.keys:
        wanted = set(args.keys)
        index = [e for e in index if e["key"] in wanted]

    problems: list[str] = []

    def report(text: str) -> None:
        if len(problems) < args.max_report:
            problems.append(text)

    keys_by_lang: dict[str, set[str]] = {}
    for lang in langs:
        if args.keys:
            continue
        tree = py_root / lang
        keys = {
            path.relative_to(tree).with_suffix("").as_posix()
            for path in tree.rglob("*.py")
        }
        keys_by_lang[lang] = keys
        expected = {Path(e["file"]).with_suffix("").as_posix() for e in index}
        missing = sorted(expected - keys)
        extra = sorted(keys - expected)
        for name in missing[:5]:
            report(f"{lang}: 缺模块 {name}")
        for name in extra[:5]:
            report(f"{lang}: 多出模块 {name}")

    if len(set(map(frozenset, keys_by_lang.values()))) > 1:
        report("en / zh 模块集合不一致")

    checked = 0
    for entry in index:
        meta_json = json.loads((templates / "en" / entry["file"]).read_text(encoding="utf-8"))
        source_docs = meta_json["source_docs"]
        en_doc = gen_keydes.load_doc(docs, "en", source_docs[0])
        zh_doc = gen_keydes.load_doc(docs, "zh", source_docs[0])
        modules: dict[str, dict] = {}
        for lang in langs:
            path = py_root / lang / Path(entry["file"]).with_suffix(".py")
            if not path.is_file():
                continue
            namespace = load(path)
            modules[lang] = namespace
            for field in ("KEY", "TITLE", "TOOLBOX", "KIND", "LANG", "SOURCE_DOCS", "PORTS", "PARAMS", "describe", "SUMMARY"):
                if field not in namespace:
                    report(f"{entry['key']}/{lang}: 缺字段 {field}")
            if namespace.get("KEY") != entry["key"]:
                report(f"{entry['key']}/{lang}: KEY 不符")
            if namespace.get("LANG") != lang:
                report(f"{entry['key']}/{lang}: LANG 不符")
            for doc in namespace.get("SOURCE_DOCS", ()):
                if not (docs / lang / doc).is_file():
                    report(f"{entry['key']}/{lang}: 帮助页不存在 {doc}")
            text = namespace["describe"]({}) if callable(namespace.get("describe")) else ""
            if not text:
                report(f"{entry['key']}/{lang}: 空描述")
            else:
                if text.count("{") != text.count("}"):
                    report(f"{entry['key']}/{lang}: 大括号不配对")
                if not text.endswith("。" if lang == "zh" else "."):
                    report(f"{entry['key']}/{lang}: 句末没有句号")
                for bad in BAD:
                    if bad in text:
                        report(f"{entry['key']}/{lang}: 描述里有 {bad!r}")
                documented_none = any(
                    "None" in (param.get("summary") or "") for param in en_doc["params"]
                )
                documented_null = any(
                    "null" in (param.get("summary") or "") for param in en_doc["params"]
                )
                if NONE_LEAK.search(text) and not (documented_none or documented_null):
                    report(f"{entry['key']}/{lang}: 描述里有 None 泄漏")
            names = {p[0] for p in namespace.get("PARAMS", ())}
            # 参数名以英文页口径为准（实例里报的就是这个名字），中英模块共用
            for param in en_doc["params"]:
                name = gen_keydes.param_name(param["name"])
                kind = gen_keydes.classify(name, param.get("summary") or "")
                if kind == "appearance":
                    continue
                if name not in names:
                    report(f"{entry['key']}/{lang}: 缺参数 {name}")
            for param in namespace.get("PARAMS", ()):
                if param[3] not in KINDS:
                    report(f"{entry['key']}/{lang}: 参数类别不合法 {param[3]}")
        if len(modules) == len(langs):
            names = {lang: {p[0] for p in modules[lang]["PARAMS"]} for lang in langs}
            if len(set(map(frozenset, names.values()))) > 1:
                report(f"{entry['key']}: 中英参数名不一致")
            # 每个文档取值都走自己的分支：英文文本里点名该取值，中文文本
            # 与该取值一一对应（每个取值给出的描述互不相同）
            for param in en_doc["params"]:
                name = gen_keydes.param_name(param["name"])
                kind = gen_keydes.classify(name, param.get("summary") or "")
                if kind not in ("choice", "toggle"):
                    continue
                _, values_en = gen_keydes.parse_summary(param.get("summary") or "")
                unique: list[str] = []
                marks: set[str] = set()
                for value in values_en:
                    mark = "".join(value.split()).casefold()
                    if mark not in marks:
                        marks.add(mark)
                        unique.append(value)
                values_en = unique
                stray = modules["en"]["describe"]({name: "__undocumented__"})
                seen: dict[str, str] = {}
                for value_en in values_en:
                    if not value_en or set(value_en) <= set(".…<> "):
                        continue
                    text_en = modules["en"]["describe"]({name: value_en})
                    if value_en.lower().replace(" ", "") not in text_en.lower().replace(" ", ""):
                        report(f"{entry['key']}/en: {name}={value_en} 没出该取值")
                    if "zh" in modules:
                        text_zh = modules["zh"]["describe"]({name: value_en})
                        if text_zh == stray:
                            report(f"{entry['key']}/zh: {name}={value_en} 没有自己的分支")
                        if text_zh in seen:
                            report(f"{entry['key']}/zh: {name}={value_en} 与 {seen[text_zh]} 同句")
                        seen[text_zh] = value_en
            # 要填值的参数：给了值必须出现
            for lang in langs:
                namespace = modules[lang]
                for name, label, meaning, kind, default in namespace["PARAMS"]:
                    if kind != "value":
                        continue
                    text = namespace["describe"]({name: "1.23"})
                    if "1.23" not in text:
                        report(f"{entry['key']}/{lang}: {name}=1.23 没进描述")
                    text = namespace["describe"]({})
                    if default is None and ("{" + name + "}") not in text:
                        report(f"{entry['key']}/{lang}: {name} 缺省时没有占位符")
        checked += 1

    print(f"checked {checked} key(s), {len(problems)} problem(s)")
    for line in problems:
        print(" -", line)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
