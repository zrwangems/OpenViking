#!/usr/bin/env python3
# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd.
# SPDX-License-Identifier: AGPL-3.0
"""Generate one Python description module per Simulink block key.

One ``describe(values)`` implementation per key and language, built from the
mined block documentation in the ``openviking-engineering-resources`` repository
(``matlab/simulink/slxhelp/{en,zh}``) and the key list of the committed
``openviking/parse/parsers/matlab/slxkeydes/{en,zh}/index.json``.  The generated
tree is committed next to those templates, so an import reads nothing else.

What a module returns is the block expression of one instance: what the block
does, its ports, its documented characteristics, and every parameter with the
value this instance carries. The sentences are verbatim help-page fragments;
generated code only supplies the glue (parameter label, ``=``, separators).

Finite parameters are code-selected, as the help page documents them:

* ``toggle`` -- documented values are exactly ``on`` / ``off``: if/else.
* ``choice`` -- at most six named modes: one branch per documented value, an
  undocumented instance value is printed as it is.
* ``value``  -- a number, expression, table or file name: the instance value,
  else the documented default, else a ``{Parameter}`` placeholder.
* ``action`` -- a dialog button: the help wording only.

Usage::

    python3 scripts/matlab/gen_slxkeydes_py.py \
        --index openviking/parse/parsers/matlab/slxkeydes/en/index.json \
        --templates openviking/parse/parsers/matlab/slxkeydes \
        --docs <engineering-resources>/matlab/simulink/slxhelp \
        --out openviking/parse/parsers/matlab/slxkeydes/py \
        [--langs en,zh] [--keys KEY ...] [--limit N]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

APPEARANCE = {
    "icon shape", "iconshape", "backgroundcolor", "background color",
    "showname", "show name", "nameplacement", "name placement",
    "showportlabels", "show port labels", "blockname", "block name",
    "图标形状", "背景色", "显示块名称", "名称位置", "显示端口标签", "块名称",
}
ACTION_WORDS = ("button", "按钮")
SHAPE_ONLY = {
    "scalar", "vector", "matrix", "array", "scalar, vector, or matrix",
    "标量", "向量", "矩阵", "数组", "标量、向量或矩阵",
}
DATA_PATTERNS = (
    "real or complex", "character vector", "expression", "1-by", "n-by",
    "row vector", "column vector", "workspace variable", "integer from",
    "positive", "nonnegative", "or matrix", "cell array", "struct", "integer",
    "整数",
    "实数或复数", "字符向量", "表达式", "行向量", "列向量", "工作区",
    "正整数", "非负", "或矩阵", "结构体", "元胞",
)
MAX_BRANCH_OPTIONS = 6
DEFAULT_MARK = re.compile(r"\s*[（(]\s*(默认|default)\s*[）)]\s*$", re.I)
DATA_TYPE_WORDS = {
    "string", "integer", "double", "single", "boolean", "bitwise", "real", "complex",
    "auto", "inherit", "on", "off", "none",
    "字符串", "整数", "双精度", "布尔", "实数", "复数",
}
VALUE_WORDS = {
    "on", "off", "auto", "inherit", "none", "true", "false", "default",
    "是", "否", "开", "关", "关闭", "打开", "无", "自动", "继承", "默认",
}
SYMBOLIC = re.compile(r"^[\[\]\(\)\d.+\-^Ee,]+$")
ABOUT_LIMIT = 240
PORT_LIMIT = 40


# ---------------------------------------------------------------- help pages


MARKDOWN = re.compile(r"\*\*|`|__(.+?)__")


BRACES = {"{": "（", "}": "）"}
DEFAULT_ANY = re.compile(r"[（(]\s*(?:默认|default)\s*[）)]", re.I)
ELLIPSIS = re.compile(r"^(?:\.{2,}|…+|<[^>]*>|\[\])$")


def clean(text: str) -> str:
    """One help fragment: no markdown, no default markers, no stray braces."""
    text = (text or "").replace("\u2019", "'")
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"\1", text)
    text = DEFAULT_ANY.sub("", text)
    text = "".join(BRACES.get(char, char) for char in text)
    return re.sub(r"\s+", " ", text).strip()


def truncate_sentences(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    cut = text[:limit]
    pos = max(cut.rfind(". "), cut.rfind("。"), cut.rfind("；"))
    return cut[: pos + 1].strip() if pos > 80 else cut.rstrip() + "…"


def flatten_prose(block: str, limit: int) -> str:
    """Description prose: paragraphs joined, bullet lists kept as clauses.

    Tables and code fences are skipped (they repeat the parameter tables), and
    the result is cut on a sentence boundary so it never ends mid-sentence.
    """
    paras: list[str] = []
    fenced = False
    bullets: list[str] = []
    for line in block.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            fenced = not fenced
            continue
        if fenced or not stripped or stripped.startswith("|"):
            continue
        if stripped.startswith("#"):
            continue
        if stripped.startswith(("- ", "* ")):
            item = stripped[2:].strip()
            if item:
                bullets.append(item.rstrip("。. "))
            continue
        if bullets:
            paras.append("、".join(b.rstrip() for b in bullets) + "。")
            bullets = []
        paras.append(stripped)
    if bullets:
        paras.append("、".join(b.rstrip() for b in bullets) + "。")
    text = " ".join(paras)
    text = re.sub(r"\s+", " ", text).strip()
    return truncate_sentences(text, limit)


def _yaml_list(block: str, field: str) -> list[dict]:
    match = re.search(r"```yaml\n(.*?)```", block, re.S)
    if not match:
        return []
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return []
    items = data.get(field) or []
    return [i for i in items if isinstance(i, dict) and i.get("name")]


def _sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    current = ""
    buf: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if current:
                sections[current] = "\n".join(buf)
            current = line[3:].strip()
            buf = []
        else:
            buf.append(line)
    if current:
        sections[current] = "\n".join(buf)
    return sections


_DOC_CACHE: dict[tuple[str, str, str], dict] = {}


def load_doc(help_root: Path, lang: str, rel: str) -> dict:
    cached = _DOC_CACHE.get((str(help_root), lang, rel))
    if cached is not None:
        return cached
    document = _read_doc(help_root, lang, rel)
    _DOC_CACHE[(str(help_root), lang, rel)] = document
    return document


def _read_doc(help_root: Path, lang: str, rel: str) -> dict:
    path = help_root / lang / rel
    if not path.is_file():
        return {"title": "", "summary": "", "about": "", "ports": [], "params": [], "traits": []}
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        text = text.split("---", 2)[2]
    sections = _sections(text)

    title = ""
    summary = ""
    started = False
    for line in text.splitlines():
        if line.startswith("# ") and not started:
            title = line[2:].strip()
            started = True
            continue
        if started and line.strip():
            summary = line.strip().lstrip("# ").strip()
            break

    desc = ""
    for name in ("Description", "描述"):
        if name in sections:
            desc = flatten_prose(sections[name], ABOUT_LIMIT)
            break

    ports = _yaml_list(sections.get("Ports", sections.get("端口", "")), "ports")
    params = _yaml_list(sections.get("Parameters", sections.get("参数", "")), "parameters")
    traits = _traits(sections.get("Block Characteristics", sections.get("模块特性", "")))
    return {
        "title": title,
        "summary": summary,
        "about": desc,
        "ports": ports,
        "params": params,
        "traits": traits,
    }


TRAIT_KEEP = (
    "direct feedthrough", "multidimensional", "variable-size", "zero-crossing",
    "多维信号", "可变大小", "过零检测", "直接馈通",
)
TRAIT_LABEL = {
    "direct feedthrough": "直接馈通",
    "multidimensional signals": "多维信号",
    "variable-size signals": "可变大小信号",
    "zero-crossing detection": "过零检测",
}
TRAIT_YES = {"yes", "是"}


def _traits(block: str) -> list[str]:
    """Capabilities the help table marks as supported (feature cells only)."""
    out: list[str] = []
    for line in block.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not cells[0]:
            continue
        head = cells[0].lower()
        if not any(word in head for word in TRAIT_KEEP):
            continue
        if cells[1].strip().lower() not in TRAIT_YES:
            continue
        label = cells[0].strip()
        if label not in out:
            out.append(label)
    return out


# ------------------------------------------------------- parameter wording


def param_name(raw: str) -> str:
    return re.sub(r"\s+", " ", clean(raw).replace("{", "").replace("}", "")).strip()


def balanced(tokens: list[str]) -> bool:
    tail = " ".join(tokens)
    return tail.count("[") == tail.count("]") and tail.count("(") == tail.count(")")


def split_default(first: str) -> tuple[str, str | None]:
    body = clean(DEFAULT_MARK.sub("", first))
    tokens = body.split(" ")
    if len(tokens) < 2:
        return body, None
    for i, token in enumerate(tokens[1:], start=1):
        if token.startswith(("[", "(", "{", '"', "'", "reshape(", "fixdt(")) and balanced(tokens[i:]):
            return " ".join(tokens[:i]).strip(), " ".join(tokens[i:])
    colons = [i for i, t in enumerate(tokens) if i > 0 and t.endswith(":")]
    if colons:
        start = colons[-1]
        return " ".join(tokens[:start]).strip(), " ".join(tokens[start:])
    if tokens[-1].lower() in VALUE_WORDS:
        return " ".join(tokens[:-1]).strip(), tokens[-1]
    caps = [i for i, t in enumerate(tokens) if i > 0 and t[:1].isupper()]
    if caps:
        return " ".join(tokens[: caps[-1]]).strip(), " ".join(tokens[caps[-1]:])
    last = tokens[-1]
    if "]" in last and "[" not in last:
        for j in range(len(tokens) - 2, -1, -1):
            if "[" in tokens[j]:
                return " ".join(tokens[:j]).strip(), " ".join(tokens[j:])
    if last.startswith("[") or SYMBOLIC.match(last) or last[:1].isdigit():
        return " ".join(tokens[:-1]).strip(), last
    if len(last) >= 2 and last[0] in "\"'\u201c\u2018" and last[-1] in "\"'\u201d\u2019":
        return " ".join(tokens[:-1]).strip(), last.strip("\"'\u201c\u201d\u2018\u2019")
    if last.lower() in DATA_TYPE_WORDS:
        return " ".join(tokens[:-1]).strip(), last
    if last.endswith(")") or last.endswith("）"):
        return " ".join(tokens[:-1]).strip(), last
    if SYMBOLIC.match(last) or last[:1].isdigit() or last[:1].isascii():
        return " ".join(tokens[:-1]).strip(), last
    if len(tokens) >= 2 and len(last) <= 8 and len(" ".join(tokens[:-1])) >= 4:
        return " ".join(tokens[:-1]).strip(), last
    return body, None


def tidy_action(text: str) -> str:
    return re.sub(r"\s*(button|按钮)\s*$", "", text, flags=re.I).strip()


def no_braces(text: str) -> str:
    return text.replace("{", "(").replace("}", ")")


def tidy(meaning: str) -> str:
    return no_braces(meaning.strip().rstrip(":,，：;；.。．").strip())


def parse_summary(summary: str) -> tuple[str, list[str]]:
    parts = [p.strip() for p in clean(summary).split("|")]
    if len(parts) < 2:
        return clean(DEFAULT_MARK.sub("", parts[0])), []
    meaning, default = split_default(parts[0])
    values: list[str] = []
    if default:
        values.append(no_braces(clean(DEFAULT_MARK.sub("", default))))
    for part in parts[1:]:
        value = no_braces(clean(DEFAULT_MARK.sub("", part)))
        if value and value not in values and not ELLIPSIS.match(value):
            values.append(value)
    return tidy(meaning), values


def is_data_value(value: str) -> bool:
    raw = value.strip()
    if raw == "[]":
        return True
    base = raw
    while True:
        stripped = re.sub(r"\s*\([^()]*\)\s*$", "", base).strip()
        if stripped != base and " " in stripped:
            base = stripped
        else:
            break
    if re.fullmatch(r"[\w.+-]+\s*\(.*\)", base) or re.fullmatch(r"\S*\（.*\）", base):
        return False
    if base.lower() in SHAPE_ONLY:
        return True
    if re.search(r"(?<![\w-])(scalar|vector|matrix|array|标量|向量|矩阵|数组)(?![\w-])", base.lower()):
        return True
    return any(word in base.lower() for word in DATA_PATTERNS)


def keep_default(value: str | None) -> bool:
    """A documented default is only shown when it reads as a concrete value.

    ``1``, ``-1``, ``[]``, ``2^0``, ``Inherit: Same as input`` are values;
    ``real or complex-valued scalar, vector, or matrix`` describes the kind of
    value to enter, so the parameter keeps its ``{placeholder}`` instead.
    """
    if value is None:
        return False
    text = value.strip()
    if not text:
        return False
    if text == "[]" or SYMBOLIC.match(text) or text.lower() in VALUE_WORDS:
        return True
    return not is_data_value(text)


def classify(name: str, summary: str) -> str:
    if name.strip().lower() in {a.lower() for a in APPEARANCE}:
        return "appearance"
    low = summary.lower().rstrip()
    if any(low.endswith(word) for word in ACTION_WORDS):
        return "action"
    _, values = parse_summary(summary)
    if not values:
        return "value"
    labels = {v.strip().lower() for v in values}
    if labels == {"on", "off"}:
        return "toggle"
    if len(values) > MAX_BRANCH_OPTIONS:
        return "value"
    for value in values:
        if is_data_value(value):
            return "value"
    if max(len(v) for v in values) > 48:
        return "value"
    return "choice"


# ------------------------------------------------------------------ modules


def literal(value) -> str:
    if value is None or isinstance(value, (bool, int, float)):
        return repr(value)
    if isinstance(value, tuple):
        return "(" + ", ".join(literal(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    return json.dumps(value, ensure_ascii=False)


def var_name(name: str) -> str:
    base = re.sub(r"\W+", "_", name).strip("_")
    if not base or base[0].isdigit():
        base = "p_" + base
    return base


HELPERS = '''
def _get(values, name):
    """取实例参数值：参数名大小写、空白不敏感；没有就返回 None。"""
    for key, value in (values or {}).items():
        if str(key).strip().casefold() == name.casefold():
            return value
    return None


def _on(value):
    """开关量：实例里可能写 on/off、true/false、1/0。"""
    return value is True or str(value).strip().casefold() in ("on", "1", "true", "yes", "开")


def _same(value, wanted):
    """选择量比较：忽略空白和大小写，Slx 与对话框的写法可能有空格差。"""
    return "".join(str(value).split()).casefold() == "".join(wanted.split()).casefold()


def _one(value):
    """一个取值写进句子：压成一行，避免长表格把描述撑爆。"""
    text = " ".join(str(value).split())
    return text[:120].rstrip() + "…" if len(text) > 120 else text
'''


def module_source(key: str, meta: dict, en: dict, loc: dict, lang: str) -> tuple[str, list]:
    zh = lang == "zh"
    en_params = en["params"]
    loc_params = loc["params"]
    page = loc if zh else en
    en_page = en

    params: list[dict] = []
    index: dict[str, dict] = {}
    for i, raw in enumerate(en_params):
        name = param_name(raw["name"])
        summary_en = clean(raw.get("summary") or "")
        other = loc_params[i] if i < len(loc_params) else raw
        label = clean(other["name"]) if zh else name
        summary_loc = clean(other.get("summary") or "") if zh else summary_en
        meaning_en, values_en = parse_summary(summary_en)
        meaning_loc, values_loc = parse_summary(summary_loc)
        kind = classify(name, summary_en)
        if kind == "appearance":
            continue
        loc_first = values_loc[0] if values_loc else None
        if len(values_loc) != len(values_en):
            # 中英页面取值个数不一致时沿用英文取值对齐，默认值仍取中文页面第一条
            values_loc = values_en
        if name in index:
            entry = index[name]
            if summary_loc not in entry["summary"]:
                entry["summary"] += " " + summary_loc
            continue
        default_en = values_en[0] if values_en else None
        default_loc = loc_first if zh and loc_first is not None else default_en
        if kind == "value" and not keep_default(default_en):
            default_en = None
            default_loc = None
        entry = {
            "name": name,
            "label": label,
            "summary": summary_loc,
            "meaning": meaning_loc or meaning_en,
            "kind": kind,
            "values_en": values_en,
            "values_loc": values_loc if zh else values_en,
            "default_en": default_en,
            "default_loc": default_loc if zh else default_en,
        }
        index[name] = entry
        params.append(entry)

    lines: list[str] = []
    add = lines.append
    add("# -*- coding: utf-8 -*-")
    add("# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。")
    add(f"# 文本来源：matlab/simulink/slxhelp/{lang}/{meta['source_docs'][0]}")
    add(f'"""块描述：{key}（{meta["toolbox"]}，{"中文" if zh else "英文"}）。')
    add("")
    add(f"key 由块本身算出（{meta['kind']}）；describe(values) 拿这一实例的参数值拼出")
    add("模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。")
    add('"""')
    add("from __future__ import annotations")
    add("")
    add(f"KEY = {literal(key)}")
    add(f"TITLE = {literal(page['title'] or key)}")
    add(f"TOOLBOX = {literal(meta['toolbox'])}")
    add(f"KIND = {literal(meta['kind'])}")
    add(f"LANG = {literal(lang)}")
    add("SOURCE_DOCS = (")
    for doc in meta["source_docs"]:
        add(f"    {literal(doc)},")
    add(")")
    add("")
    add("# 帮助原文：标题下的一句话用途")
    add(f"SUMMARY = {literal(clean(page['summary']) or clean(en_page['summary']))}")
    about = clean(page["about"]) or clean(en_page["about"]) or clean(page["summary"])
    add("# 帮助原文：描述正文（段落与列表，压成一段）")
    add(f"ABOUT = {literal(about)}")
    add("")
    add("# 端口：(名称, 方向, 说明)")
    add("PORTS = (")
    for port in page["ports"]:
        add(
            "    ("
            f"{literal(clean(str(port.get('name') or '')))}, "
            f"{literal(clean(str(port.get('direction') or '')))}, "
            f"{literal(clean(str(port.get('summary') or '')))}"
            "),"
        )
    add(")")
    add("")
    add("PORT_LIMIT = 40")
    add("")
    add("# 帮助原文：模块特性（表格首列）")
    add(f"TRAITS = {literal(tuple(page['traits'] or en_page['traits']))}")
    add("")
    add("# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)")
    add("# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮")
    add("# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上")
    add("PARAMS = (")
    for p in params:
        add(
            "    ("
            f"{literal(p['name'])}, {literal(p['label'])}, {literal(p['meaning'])}, "
            f"{literal(p['kind'])}, {literal(p['default_en'])}"
            "),"
        )
    add(")")
    add("")
    add("")
    add(HELPERS.strip())
    add("")
    add("")
    add("def _ports_text():")
    add('    """端口一句：几个口、名字、方向与帮助原文的说明。"""')
    add('    if not PORTS:')
    add('        return "块无外部端口" if LANG == "zh" else "No external ports"')
    add('    if LANG == "zh":')
    add('        sides = {"input": "输入", "output": "输出", "conn": "连接输入", "lconn": "连接输入", "rconn": "连接输出"}')
    add('        head = f"{len(PORTS)} 个端口"')
    add('        joiner = "、"; sep = "；"')
    add("    else:")
    add('        sides = {"input": "input", "output": "output", "conn": "connection", "lconn": "connection", "rconn": "connection"}')
    add('        head = f"{len(PORTS)} port(s)"')
    add('        joiner = ", "; sep = "; "')
    add("    groups = []")
    add("    for name, direction, summary in PORTS:")
    add('        text = _cut(summary.split(" | ")[0].rstrip("，,、;； "))')
    add("        mark = (direction, text)")
    add("        if groups and groups[-1][0] == mark:")
    add("            groups[-1][1].append(name)")
    add("        else:")
    add("            groups.append([mark, [name]])")
    add("    detail = []")
    add("    for (direction, text), names in groups:")
    add("        side = sides.get(direction, direction)")
    add('        label = "、".join(names)')
    add('        if text:')
    add('            detail.append(f"{label}（{side}，{text}）" if LANG == "zh" else f"{label} ({side}: {text})")')
    add("        else:")
    add('            detail.append(f"{label}（{side}）" if LANG == "zh" else f"{label} ({side})")')
    add("    return head + sep + joiner.join(detail)")
    add("")
    add("")
    add("def _cut(text):")
    add('    """端口说明取头一段，超长按词边界截断，不从词中间切。"""')
    add("    if len(text) <= PORT_LIMIT:")
    add("        return text")
    add("    cut = text[:PORT_LIMIT]")
    add("    space = cut.rfind(\" \")")
    add("    return cut[:space] if space > 12 else cut")
    add("")
    add("")
    add("def _traits_text():")
    add('    """特性一句：帮助页「模块特性」表里与行为有关的项。"""')
    add("    if not TRAITS:")
    add('        return ""')
    add('    return ("特性：" if LANG == "zh" else "Characteristics: ") + ("、".join(TRAITS) if LANG == "zh" else ", ".join(TRAITS))')
    add("")
    add("")
    add("def describe(values=None):")
    add('    """按这一实例的参数值返回模块表达式（一段话）。"""')
    add("    values = values or {}")
    add("    parts = []")
    add("    if SUMMARY:")
    add("        parts.append(SUMMARY)")
    add("    if ABOUT and ABOUT != SUMMARY:")
    add("        parts.append(ABOUT)")
    add("    parts.append(_ports_text())")
    add("    traits = _traits_text()")
    add("    if traits:")
    add("        parts.append(traits)")
    add("    _describe_params(values, parts)")
    add("    return _join(parts)")
    add("")
    add("")
    add("def _join(parts):")
    add('    """句间用分号，去掉重复的句末标点，压成一行。"""')
    add("    cleaned = []")
    add("    for part in parts:")
    add('        text = " ".join(str(part or "").split())')
    add('        for mark in "。！？；，、：":')
    add('            text = text.replace(mark + " ", mark)')
    add('        if text and text[-1] in "。．.;；,，、":')
    add('            if " = " not in text or text[-1] in "。．；，、":')
    add("                text = text[:-1].rstrip()")
    add("        if text:")
    add("            cleaned.append(text)")
    add("    if not cleaned:")
    add('        return ""')
    add('    sep = "；" if LANG == "zh" else "; "')
    add('    end = "。" if LANG == "zh" else "."')
    add('    return sep.join(cleaned) + end')
    add("")
    add("")
    add("def _describe_params(values, parts):")
    add('    """每个参数一段：开关量与选择量走文档取值分支，要填值的取实例值。"""')
    add(PARAMS_MARKER)
    add("")
    return "\n".join(lines) + "\n", params


PARAMS_MARKER = "    __PARAMS_BODY__"


def param_lines(params: list[dict], lang: str) -> list[str]:
    lines: list[str] = []
    on_text = TURN[lang]["on"]
    off_text = TURN[lang]["off"]
    for p in params:
        name = p["name"]
        meaning = p["meaning"] or p["label"] or name
        kind = p["kind"]
        lines.append("    " + f"# {p['label']}：{KIND_TEXT.get(kind, kind)}")
        if kind == "action":
            lines.append(f"    parts.append({literal(tidy_action(meaning))})")
            continue
        lines.append(f"    _v = _get(values, {literal(name)})")
        if kind == "value":
            default_loc = p["default_loc"]
            if default_loc is not None:
                lines.append(f"    if _v in (None, ''):")
                lines.append(f"        parts.append({literal(meaning + ' = ' + default_loc)})")
                lines.append("    else:")
                lines.append(f"        parts.append({literal(meaning + ' = ')} + _one(_v))")
            else:
                lines.append("    if _v in (None, ''):")
                lines.append(f"        parts.append({literal(meaning + ' = ' + '{' + name + '}')})")
                lines.append("    else:")
                lines.append(f"        parts.append({literal(meaning + ' = ')} + _one(_v))")
            continue
        if kind == "toggle":
            default_on = str(p["values_en"][0]).strip().lower() == "on" if p["values_en"] else False
            default_text = on_text if default_on else off_text
            lines.append("    if _v is None:")
            lines.append(f"        parts.append({literal(meaning + ' = ' + default_text)})")
            lines.append("    elif _on(_v):")
            lines.append(f"        parts.append({literal(meaning + ' = ' + on_text)})")
            lines.append("    else:")
            lines.append(f"        parts.append({literal(meaning + ' = ' + off_text)})")
            continue
        values_en = p["values_en"]
        values_loc = p["values_loc"] or values_en
        if len(values_loc) == len(values_en):
            kept_en: list[str] = []
            kept_loc: list[str] = []
            seen: set[str] = set()
            for value_en, value_loc in zip(values_en, values_loc):
                mark = "".join(value_en.split()).casefold()
                if mark in seen:
                    continue
                seen.add(mark)
                kept_en.append(value_en)
                kept_loc.append(value_loc)
            values_en, values_loc = kept_en, kept_loc
        default_loc = p["default_loc"]
        first = "if"
        if default_loc is not None:
            lines.append("    if _v is None:")
            lines.append(f"        parts.append({literal(meaning + ' = ' + default_loc)})")
            first = "elif"
        for value_en, value_loc in zip(values_en, values_loc):
            lines.append(f"    {first} _same(_v, {literal(value_en)}):")
            lines.append(f"        parts.append({literal(meaning + ' = ' + value_loc)})")
            first = "elif"
        lines.append("    else:")
        lines.append(f"        parts.append({literal(meaning + ' = ')} + _one(_v))")
    return lines


KIND_TEXT = {
    "toggle": "开关量，if/else 分支",
    "choice": "选择量，按文档取值分支",
    "value": "要填值或数据，取实例值或占位符",
    "action": "按钮型，只有帮助说明",
}
TURN = {"zh": {"on": "开", "off": "关"}, "en": {"on": "on", "off": "off"}}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--templates", required=True)
    ap.add_argument("--docs", required=True, dest="help_root")
    ap.add_argument("--out", required=True)
    ap.add_argument("--langs", default="en,zh")
    ap.add_argument("--keys", nargs="*")
    ap.add_argument("--limit", type=int)
    args = ap.parse_args()

    langs = [x.strip() for x in args.langs.split(",") if x.strip()]
    templates = Path(args.templates)
    help_root = Path(args.help_root)
    out_root = Path(args.out)
    index = json.loads(Path(args.index).read_text(encoding="utf-8"))
    if args.keys:
        wanted = set(args.keys)
        index = [e for e in index if e["key"] in wanted]
    if args.limit:
        index = index[: args.limit]

    written = 0
    for entry in index:
        meta_json = json.loads((templates / "en" / entry["file"]).read_text(encoding="utf-8"))
        meta = {
            "key": entry["key"],
            "toolbox": entry["toolbox"],
            "kind": meta_json["kind"],
            "source_docs": meta_json["source_docs"],
        }
        en = load_doc(help_root, "en", meta["source_docs"][0])
        zh = load_doc(help_root, "zh", meta["source_docs"][0])
        for lang in langs:
            source, params = module_source(entry["key"], meta, en, zh, lang)
            body = "\n".join(param_lines(params, lang))
            target = out_root / lang / entry["file"].replace(".json", ".py")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(source.replace(PARAMS_MARKER, body), encoding="utf-8")
            written += 1
    print(f"wrote {written} module(s) under {out_root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
