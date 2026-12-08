# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Math Operations/Assignment.md
"""块描述：Assignment（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Assignment"
TITLE = "Assignment"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Math Operations/Assignment.md",
    "HDL Coder/Math Operations/Assignment.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Assign values to specified elements of signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Assignment block assigns values to specified elements of the signal. You specify the indices of the elements to be assigned values either by entering the indices in the block dialog box or by connecting an external indices source or sou…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Y0", "input", "Initial value of output signal scalar | vector"),
    ("U", "input", "Input data port scalar | vector"),
    ("IndxN", "input", "N th index signal scalar | vector"),
    ("Y", "output", "Output signal with assigned values scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of output dimensions", "Number of output dimensions", "Number of dimensions of the output signal", "value", "1"),
    ("Index mode", "Index mode", "Index mode", "choice", "One-based"),
    ("Index Option", "Index Option", "Index method for elements Index vector", "value", "(dialog)"),
    ("Index", "Index", "Index of elements", "value", "1"),
    ("Output Size", "Output Size", "Width of block output signal", "value", "1"),
    ("Initialize output (Y)", "Initialize output (Y)", "How to initialize output signal", "choice", "Initialize using input port <Y0>"),
    ("Action if any output element is not assigned", "Action if any output element is not assigned", "Option to produce warning or error", "choice", "Warning"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Check for out-of-range index in accelerated simulation", "Check for out-of-range index in accelerated simulation", "Option to check for out-of-range index values in accelerator and rapid accelerator simulation modes", "toggle", "off"),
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
    # Number of output dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of output dimensions")
    if _v in (None, ''):
        parts.append("Number of dimensions of the output signal = 1")
    else:
        parts.append("Number of dimensions of the output signal = " + _one(_v))
    # Index mode：选择量，按文档取值分支
    _v = _get(values, "Index mode")
    if _v is None:
        parts.append("Index mode = One-based")
    elif _same(_v, "One-based"):
        parts.append("Index mode = One-based")
    elif _same(_v, "Zero-based"):
        parts.append("Index mode = Zero-based")
    else:
        parts.append("Index mode = " + _one(_v))
    # Index Option：要填值或数据，取实例值或占位符
    _v = _get(values, "Index Option")
    if _v in (None, ''):
        parts.append("Index method for elements Index vector = (dialog)")
    else:
        parts.append("Index method for elements Index vector = " + _one(_v))
    # Index：要填值或数据，取实例值或占位符
    _v = _get(values, "Index")
    if _v in (None, ''):
        parts.append("Index of elements = 1")
    else:
        parts.append("Index of elements = " + _one(_v))
    # Output Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Size")
    if _v in (None, ''):
        parts.append("Width of block output signal = 1")
    else:
        parts.append("Width of block output signal = " + _one(_v))
    # Initialize output (Y)：选择量，按文档取值分支
    _v = _get(values, "Initialize output (Y)")
    if _v is None:
        parts.append("How to initialize output signal = Initialize using input port <Y0>")
    elif _same(_v, "Initialize using input port <Y0>"):
        parts.append("How to initialize output signal = Initialize using input port <Y0>")
    elif _same(_v, "Specify size for each dimension in the table"):
        parts.append("How to initialize output signal = Specify size for each dimension in the table")
    else:
        parts.append("How to initialize output signal = " + _one(_v))
    # Action if any output element is not assigned：选择量，按文档取值分支
    _v = _get(values, "Action if any output element is not assigned")
    if _v is None:
        parts.append("Option to produce warning or error = Warning")
    elif _same(_v, "Warning"):
        parts.append("Option to produce warning or error = Warning")
    elif _same(_v, "Error"):
        parts.append("Option to produce warning or error = Error")
    elif _same(_v, "None"):
        parts.append("Option to produce warning or error = None")
    else:
        parts.append("Option to produce warning or error = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Check for out-of-range index in accelerated simulation：开关量，if/else 分支
    _v = _get(values, "Check for out-of-range index in accelerated simulation")
    if _v is None:
        parts.append("Option to check for out-of-range index values in accelerator and rapid accelerator simulation modes = off")
    elif _on(_v):
        parts.append("Option to check for out-of-range index values in accelerator and rapid accelerator simulation modes = on")
    else:
        parts.append("Option to check for out-of-range index values in accelerator and rapid accelerator simulation modes = off")

