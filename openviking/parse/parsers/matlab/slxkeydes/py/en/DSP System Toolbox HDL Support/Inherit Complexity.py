# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox HDL Support/Signal Management/Inherit_Complexity.md
"""块描述：Inherit Complexity（DSP System Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Inherit Complexity"
TITLE = "Inherit Complexity"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Signal Management/Inherit_Complexity.md",
    "DSP System Toolbox/Signal Management/Signal Attributes/Inherit_Complexity.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Select subset of rows or columns from input"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Variable Selector block extracts a subset of rows or columns from the M-by-N input matrix u at each input port. You specify the number of input and output ports in the Number of input signals parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("InN", "input", "N th input signal scalar | vector | matrix"),
    ("Idx", "input", "Index vector scalar | vector"),
    ("OutN", "output", "N th Output signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of input signals", "Number of input signals", "Number of inputs", "value", "1"),
    ("Select", "Select", "Select dimension", "choice", "Rows"),
    ("Selector mode", "Selector mode", "Indexing mode", "choice", "Variable"),
    ("Elements", "Elements", "Selected elements", "value", "[1 3]"),
    ("Index mode", "Index mode", "Index mode", "choice", "Zero-based"),
    ("Invalid index", "Invalid index", "Error handling Clip", "choice", "Index"),
    ("Fill empty spaces in outputs (for logical indexing)", "Fill empty spaces in outputs (for logical indexing)", "Fill in empty spaces in outputs", "toggle", "on"),
    ("Fill values", "Fill values", "Fill values", "value", "0"),
)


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


def _ports_text():
    """端口一句：几个口、名字、方向与帮助原文的说明。"""
    if not PORTS:
        return "块无外部端口" if LANG == "zh" else "No external ports"
    if LANG == "zh":
        sides = {"input": "输入", "output": "输出", "conn": "连接输入", "lconn": "连接输入", "rconn": "连接输出"}
        head = f"{len(PORTS)} 个端口"
        joiner = "、"; sep = "；"
    else:
        sides = {"input": "input", "output": "output", "conn": "connection", "lconn": "connection", "rconn": "connection"}
        head = f"{len(PORTS)} port(s)"
        joiner = ", "; sep = "; "
    groups = []
    for name, direction, summary in PORTS:
        text = _cut(summary.split(" | ")[0].rstrip("，,、;； "))
        mark = (direction, text)
        if groups and groups[-1][0] == mark:
            groups[-1][1].append(name)
        else:
            groups.append([mark, [name]])
    detail = []
    for (direction, text), names in groups:
        side = sides.get(direction, direction)
        label = "、".join(names)
        if text:
            detail.append(f"{label}（{side}，{text}）" if LANG == "zh" else f"{label} ({side}: {text})")
        else:
            detail.append(f"{label}（{side}）" if LANG == "zh" else f"{label} ({side})")
    return head + sep + joiner.join(detail)


def _cut(text):
    """端口说明取头一段，超长按词边界截断，不从词中间切。"""
    if len(text) <= PORT_LIMIT:
        return text
    cut = text[:PORT_LIMIT]
    space = cut.rfind(" ")
    return cut[:space] if space > 12 else cut


def _traits_text():
    """特性一句：帮助页「模块特性」表里与行为有关的项。"""
    if not TRAITS:
        return ""
    return ("特性：" if LANG == "zh" else "Characteristics: ") + ("、".join(TRAITS) if LANG == "zh" else ", ".join(TRAITS))


def describe(values=None):
    """按这一实例的参数值返回模块表达式（一段话）。"""
    values = values or {}
    parts = []
    if SUMMARY:
        parts.append(SUMMARY)
    if ABOUT and ABOUT != SUMMARY:
        parts.append(ABOUT)
    parts.append(_ports_text())
    traits = _traits_text()
    if traits:
        parts.append(traits)
    _describe_params(values, parts)
    return _join(parts)


def _join(parts):
    """句间用分号，去掉重复的句末标点，压成一行。"""
    cleaned = []
    for part in parts:
        text = " ".join(str(part or "").split())
        for mark in "。！？；，、：":
            text = text.replace(mark + " ", mark)
        if text and text[-1] in "。．.;；,，、":
            if " = " not in text or text[-1] in "。．；，、":
                text = text[:-1].rstrip()
        if text:
            cleaned.append(text)
    if not cleaned:
        return ""
    sep = "；" if LANG == "zh" else "; "
    end = "。" if LANG == "zh" else "."
    return sep.join(cleaned) + end


def _describe_params(values, parts):
    """每个参数一段：开关量与选择量走文档取值分支，要填值的取实例值。"""
    # Number of input signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input signals")
    if _v in (None, ''):
        parts.append("Number of inputs = 1")
    else:
        parts.append("Number of inputs = " + _one(_v))
    # Select：选择量，按文档取值分支
    _v = _get(values, "Select")
    if _v is None:
        parts.append("Select dimension = Rows")
    elif _same(_v, "Rows"):
        parts.append("Select dimension = Rows")
    elif _same(_v, "Columns"):
        parts.append("Select dimension = Columns")
    else:
        parts.append("Select dimension = " + _one(_v))
    # Selector mode：选择量，按文档取值分支
    _v = _get(values, "Selector mode")
    if _v is None:
        parts.append("Indexing mode = Variable")
    elif _same(_v, "Variable"):
        parts.append("Indexing mode = Variable")
    elif _same(_v, "Fixed"):
        parts.append("Indexing mode = Fixed")
    else:
        parts.append("Indexing mode = " + _one(_v))
    # Elements：要填值或数据，取实例值或占位符
    _v = _get(values, "Elements")
    if _v in (None, ''):
        parts.append("Selected elements = [1 3]")
    else:
        parts.append("Selected elements = " + _one(_v))
    # Index mode：选择量，按文档取值分支
    _v = _get(values, "Index mode")
    if _v is None:
        parts.append("Index mode = Zero-based")
    elif _same(_v, "Zero-based"):
        parts.append("Index mode = Zero-based")
    elif _same(_v, "One-based"):
        parts.append("Index mode = One-based")
    else:
        parts.append("Index mode = " + _one(_v))
    # Invalid index：选择量，按文档取值分支
    _v = _get(values, "Invalid index")
    if _v is None:
        parts.append("Error handling Clip = Index")
    elif _same(_v, "Index"):
        parts.append("Error handling Clip = Index")
    elif _same(_v, "Clip and Warn"):
        parts.append("Error handling Clip = Clip and Warn")
    elif _same(_v, "Generate Error"):
        parts.append("Error handling Clip = Generate Error")
    else:
        parts.append("Error handling Clip = " + _one(_v))
    # Fill empty spaces in outputs (for logical indexing)：开关量，if/else 分支
    _v = _get(values, "Fill empty spaces in outputs (for logical indexing)")
    if _v is None:
        parts.append("Fill in empty spaces in outputs = on")
    elif _on(_v):
        parts.append("Fill in empty spaces in outputs = on")
    else:
        parts.append("Fill in empty spaces in outputs = off")
    # Fill values：要填值或数据，取实例值或占位符
    _v = _get(values, "Fill values")
    if _v in (None, ''):
        parts.append("Fill values = 0")
    else:
        parts.append("Fill values = " + _one(_v))

