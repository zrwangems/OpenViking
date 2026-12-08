# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/AUTOSAR Blockset/Classic Platform/Library Routines/Interpolation/Curve.md
"""块描述：Curve（AUTOSAR Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Curve"
TITLE = "Curve"
TOOLBOX = "AUTOSAR Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "AUTOSAR Blockset/Classic Platform/Library Routines/Interpolation/Curve.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Approximate one-dimensional function"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Curve block performs one-dimensional interpolated table lookup, including index searches. The table is a sampled representation of a function. Breakpoint sets relate the input values to positions in the table."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u1", "input", "First-dimension inputs scalar | vector | matrix"),
    ("Port_1", "output", "Output computed by looking up or estimating table values scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Targeted Routine Library", "Targeted Routine Library", "Indicates the AUTOSAR routine library used for block code replacement IFX", "choice", "(fixed-point)"),
    ("Targeted Routine", "Targeted Routine", "AUTOSAR library routine used for code replacement", "choice", "Ifx_IntIpoCur"),
    ("Data specification", "Data specification", "Method of table and breakpoint specification", "choice", "Table and breakpoints"),
    ("Name", "Name", "Name of the lookup table object", "value", "[]"),
    ("Table data", "Table data", "Define the table of output values", "value", "[1 2 4]"),
    ("Breakpoints specification", "Breakpoints specification", "Method of breakpoint specification", "choice", "Explicit values"),
    ("Breakpoints", "Breakpoints", "Explicit breakpoint values, or first point and spacing of breakpoints", "value", "[10,22,31]"),
    ("First point", "First point", "First point in evenly spaced breakpoint data", "value", "1"),
    ("Spacing", "Spacing", "Spacing between evenly spaced breakpoints", "value", "1"),
    ("Edit table and breakpoints", "Edit table and breakpoints", "Launch Lookup Table Editor dialog box button", "action", None),
    ("Index search method", "Index search method", "Method of calculating table indices", "choice", "Linear search"),
    ("Begin index search using previous index result", "Begin index search using previous index result", "Start using the index from the previous time step", "toggle", "off"),
    ("Interpolation method", "Interpolation method", "Method of interpolation between breakpoint values", "choice", "Linear point-slope"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "choice", "Zero"),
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
    # Targeted Routine Library：选择量，按文档取值分支
    _v = _get(values, "Targeted Routine Library")
    if _v is None:
        parts.append("Indicates the AUTOSAR routine library used for block code replacement IFX = (fixed-point)")
    elif _same(_v, "(fixed-point)"):
        parts.append("Indicates the AUTOSAR routine library used for block code replacement IFX = (fixed-point)")
    elif _same(_v, "IFL (floating-point)"):
        parts.append("Indicates the AUTOSAR routine library used for block code replacement IFX = IFL (floating-point)")
    else:
        parts.append("Indicates the AUTOSAR routine library used for block code replacement IFX = " + _one(_v))
    # Targeted Routine：选择量，按文档取值分支
    _v = _get(values, "Targeted Routine")
    if _v is None:
        parts.append("AUTOSAR library routine used for code replacement = Ifx_IntIpoCur")
    elif _same(_v, "Ifx_IntIpoCur"):
        parts.append("AUTOSAR library routine used for code replacement = Ifx_IntIpoCur")
    elif _same(_v, "Ifl_IntIpoCur"):
        parts.append("AUTOSAR library routine used for code replacement = Ifl_IntIpoCur")
    else:
        parts.append("AUTOSAR library routine used for code replacement = " + _one(_v))
    # Data specification：选择量，按文档取值分支
    _v = _get(values, "Data specification")
    if _v is None:
        parts.append("Method of table and breakpoint specification = Table and breakpoints")
    elif _same(_v, "Table and breakpoints"):
        parts.append("Method of table and breakpoint specification = Table and breakpoints")
    elif _same(_v, "Lookup table object"):
        parts.append("Method of table and breakpoint specification = Lookup table object")
    else:
        parts.append("Method of table and breakpoint specification = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("Name of the lookup table object = []")
    else:
        parts.append("Name of the lookup table object = " + _one(_v))
    # Table data：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("Define the table of output values = [1 2 4]")
    else:
        parts.append("Define the table of output values = " + _one(_v))
    # Breakpoints specification：选择量，按文档取值分支
    _v = _get(values, "Breakpoints specification")
    if _v is None:
        parts.append("Method of breakpoint specification = Explicit values")
    elif _same(_v, "Explicit values"):
        parts.append("Method of breakpoint specification = Explicit values")
    elif _same(_v, "Even spacing"):
        parts.append("Method of breakpoint specification = Even spacing")
    else:
        parts.append("Method of breakpoint specification = " + _one(_v))
    # Breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("Explicit breakpoint values, or first point and spacing of breakpoints = [10,22,31]")
    else:
        parts.append("Explicit breakpoint values, or first point and spacing of breakpoints = " + _one(_v))
    # First point：要填值或数据，取实例值或占位符
    _v = _get(values, "First point")
    if _v in (None, ''):
        parts.append("First point in evenly spaced breakpoint data = 1")
    else:
        parts.append("First point in evenly spaced breakpoint data = " + _one(_v))
    # Spacing：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing")
    if _v in (None, ''):
        parts.append("Spacing between evenly spaced breakpoints = 1")
    else:
        parts.append("Spacing between evenly spaced breakpoints = " + _one(_v))
    # Edit table and breakpoints：按钮型，只有帮助说明
    parts.append("Launch Lookup Table Editor dialog box")
    # Index search method：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("Method of calculating table indices = Linear search")
    elif _same(_v, "Linear search"):
        parts.append("Method of calculating table indices = Linear search")
    elif _same(_v, "Evenly spaced points"):
        parts.append("Method of calculating table indices = Evenly spaced points")
    elif _same(_v, "Binary search"):
        parts.append("Method of calculating table indices = Binary search")
    else:
        parts.append("Method of calculating table indices = " + _one(_v))
    # Begin index search using previous index result：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("Start using the index from the previous time step = off")
    elif _on(_v):
        parts.append("Start using the index from the previous time step = on")
    else:
        parts.append("Start using the index from the previous time step = off")
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Method of interpolation between breakpoint values = Linear point-slope")
    elif _same(_v, "Linear point-slope"):
        parts.append("Method of interpolation between breakpoint values = Linear point-slope")
    elif _same(_v, "Flat"):
        parts.append("Method of interpolation between breakpoint values = Flat")
    else:
        parts.append("Method of interpolation between breakpoint values = " + _one(_v))
    # Integer rounding mode：选择量，按文档取值分支
    _v = _get(values, "Integer rounding mode")
    if _v is None:
        parts.append("Rounding mode for fixed-point operations = Zero")
    elif _same(_v, "Zero"):
        parts.append("Rounding mode for fixed-point operations = Zero")
    elif _same(_v, "Round"):
        parts.append("Rounding mode for fixed-point operations = Round")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))

