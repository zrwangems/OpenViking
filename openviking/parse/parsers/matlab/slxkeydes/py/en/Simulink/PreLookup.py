# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Lookup Tables/Prelookup.md
"""块描述：PreLookup（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PreLookup"
TITLE = "Prelookup"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Lookup Tables/Prelookup.md",
    "Simulink/Quick Insert/Lookup Tables/Index_Search.md",
    "HDL Coder/Lookup Tables/Prelookup.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute index and fraction for Interpolation Using Prelookup block"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Prelookup block calculates the index and interval fraction that specify how its input value u relates to the breakpoint data set. The Prelookup block works best with the Interpolation Using Prelookup block."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal, u scalar | vector | matrix"),
    ("bp", "input", "Breakpoint data 1-D vector of real-valued signals"),
    ("k", "output", "Index of the interval containing the input, u scalar | vector | matrix"),
    ("f", "output", "Fraction representing the normalized position of the input, u, within the interval, k scalar | vector | matrix"),
    ("Port_2", "output", "Bus containing index, k, and fraction, f bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specification", "Specification", "Choose how to enter breakpoint data", "choice", "Explicit values"),
    ("Source", "Source", "Specify source of breakpoint data", "choice", "Dialog"),
    ("Value", "Value", "Breakpoint data values", "value", "[10:10:110]"),
    ("First point", "First point", "First point in evenly spaced breakpoint data", "value", "10"),
    ("Spacing", "Spacing", "Spacing between evenly spaced breakpoints", "value", "10"),
    ("Number of points", "Number of points", "Number of evenly spaced points", "value", "11"),
    ("Name", "Name", "Name of a Simulink.Breakpoint object no", "choice", "default"),
    ("Output selection", "Output selection", "Specify the signals the block outputs", "choice", "Index and fraction"),
    ("Index search method", "Index search method", "Method for searching breakpoint data", "choice", "Binary search"),
    ("Begin index search using previous index result", "Begin index search using previous index result", "Start search using the index found at the previous time step", "toggle", "off"),
    ("Extrapolation method", "Extrapolation method", "Method for handling out-of-range input values", "choice", "Clip"),
    ("Use last breakpoint for input at or above upper limit", "Use last breakpoint for input at or above upper limit", "Method of handling inputs at or above upper limit", "toggle", "off"),
    ("Assume input is within range", "Assume input is within range", "Option to check for out-of-range input values", "toggle", "off"),
    ("Diagnostic for out-of-range input", "Diagnostic for out-of-range input", "Block action when input is out of range", "choice", "None"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Breakpoint", "Breakpoint", "Breakpoint data type", "value", "Inherit: Same as input"),
    ("Index", "Index", "Index data type", "value", "uint32"),
    ("Fraction", "Fraction", "Fraction data type", "choice", "Inherit: Inherit via internal rule"),
    ("Output", "Output", "Output data type", "choice", "Inherit: auto"),
    ("Breakpoint Minimum", "Breakpoint Minimum", "Minimum value breakpoint data can have", "value", "[]"),
    ("Breakpoint Maximum", "Breakpoint Maximum", "Maximum value breakpoint data can have", "value", "[]"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding Output data type", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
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
    # Specification：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("Choose how to enter breakpoint data = Explicit values")
    elif _same(_v, "Explicit values"):
        parts.append("Choose how to enter breakpoint data = Explicit values")
    elif _same(_v, "Even spacing"):
        parts.append("Choose how to enter breakpoint data = Even spacing")
    elif _same(_v, "Breakpoint object"):
        parts.append("Choose how to enter breakpoint data = Breakpoint object")
    else:
        parts.append("Choose how to enter breakpoint data = " + _one(_v))
    # Source：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("Specify source of breakpoint data = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Specify source of breakpoint data = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Specify source of breakpoint data = Input port")
    else:
        parts.append("Specify source of breakpoint data = " + _one(_v))
    # Value：要填值或数据，取实例值或占位符
    _v = _get(values, "Value")
    if _v in (None, ''):
        parts.append("Breakpoint data values = [10:10:110]")
    else:
        parts.append("Breakpoint data values = " + _one(_v))
    # First point：要填值或数据，取实例值或占位符
    _v = _get(values, "First point")
    if _v in (None, ''):
        parts.append("First point in evenly spaced breakpoint data = 10")
    else:
        parts.append("First point in evenly spaced breakpoint data = " + _one(_v))
    # Spacing：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing")
    if _v in (None, ''):
        parts.append("Spacing between evenly spaced breakpoints = 10")
    else:
        parts.append("Spacing between evenly spaced breakpoints = " + _one(_v))
    # Number of points：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of points")
    if _v in (None, ''):
        parts.append("Number of evenly spaced points = 11")
    else:
        parts.append("Number of evenly spaced points = " + _one(_v))
    # Name：选择量，按文档取值分支
    _v = _get(values, "Name")
    if _v is None:
        parts.append("Name of a Simulink.Breakpoint object no = default")
    elif _same(_v, "default"):
        parts.append("Name of a Simulink.Breakpoint object no = default")
    elif _same(_v, "Simulink.Breakpoint object"):
        parts.append("Name of a Simulink.Breakpoint object no = Simulink.Breakpoint object")
    else:
        parts.append("Name of a Simulink.Breakpoint object no = " + _one(_v))
    # Output selection：选择量，按文档取值分支
    _v = _get(values, "Output selection")
    if _v is None:
        parts.append("Specify the signals the block outputs = Index and fraction")
    elif _same(_v, "Index and fraction"):
        parts.append("Specify the signals the block outputs = Index and fraction")
    elif _same(_v, "Index and fraction as bus"):
        parts.append("Specify the signals the block outputs = Index and fraction as bus")
    elif _same(_v, "Index only"):
        parts.append("Specify the signals the block outputs = Index only")
    else:
        parts.append("Specify the signals the block outputs = " + _one(_v))
    # Index search method：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("Method for searching breakpoint data = Binary search")
    elif _same(_v, "Binary search"):
        parts.append("Method for searching breakpoint data = Binary search")
    elif _same(_v, "Linear search"):
        parts.append("Method for searching breakpoint data = Linear search")
    elif _same(_v, "Evenly spaced points"):
        parts.append("Method for searching breakpoint data = Evenly spaced points")
    else:
        parts.append("Method for searching breakpoint data = " + _one(_v))
    # Begin index search using previous index result：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("Start search using the index found at the previous time step = off")
    elif _on(_v):
        parts.append("Start search using the index found at the previous time step = on")
    else:
        parts.append("Start search using the index found at the previous time step = off")
    # Extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("Method for handling out-of-range input values = Clip")
    elif _same(_v, "Clip"):
        parts.append("Method for handling out-of-range input values = Clip")
    elif _same(_v, "Linear"):
        parts.append("Method for handling out-of-range input values = Linear")
    else:
        parts.append("Method for handling out-of-range input values = " + _one(_v))
    # Use last breakpoint for input at or above upper limit：开关量，if/else 分支
    _v = _get(values, "Use last breakpoint for input at or above upper limit")
    if _v is None:
        parts.append("Method of handling inputs at or above upper limit = off")
    elif _on(_v):
        parts.append("Method of handling inputs at or above upper limit = on")
    else:
        parts.append("Method of handling inputs at or above upper limit = off")
    # Assume input is within range：开关量，if/else 分支
    _v = _get(values, "Assume input is within range")
    if _v is None:
        parts.append("Option to check for out-of-range input values = off")
    elif _on(_v):
        parts.append("Option to check for out-of-range input values = on")
    else:
        parts.append("Option to check for out-of-range input values = off")
    # Diagnostic for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for out-of-range input")
    if _v is None:
        parts.append("Block action when input is out of range = None")
    elif _same(_v, "None"):
        parts.append("Block action when input is out of range = None")
    elif _same(_v, "Warning"):
        parts.append("Block action when input is out of range = Warning")
    elif _same(_v, "Error"):
        parts.append("Block action when input is out of range = Error")
    else:
        parts.append("Block action when input is out of range = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Breakpoint：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoint")
    if _v in (None, ''):
        parts.append("Breakpoint data type = Inherit: Same as input")
    else:
        parts.append("Breakpoint data type = " + _one(_v))
    # Index：要填值或数据，取实例值或占位符
    _v = _get(values, "Index")
    if _v in (None, ''):
        parts.append("Index data type = uint32")
    else:
        parts.append("Index data type = " + _one(_v))
    # Fraction：选择量，按文档取值分支
    _v = _get(values, "Fraction")
    if _v is None:
        parts.append("Fraction data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Fraction data type = Inherit: Inherit via internal rule")
    elif _same(_v, "double"):
        parts.append("Fraction data type = double")
    elif _same(_v, "single"):
        parts.append("Fraction data type = single")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Fraction data type = fixdt(1,16,0)")
    else:
        parts.append("Fraction data type = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output data type = Inherit: auto")
    elif _same(_v, "Inherit: auto"):
        parts.append("Output data type = Inherit: auto")
    elif _same(_v, "bus:"):
        parts.append("Output data type = bus:")
    else:
        parts.append("Output data type = " + _one(_v))
    # Breakpoint Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoint Minimum")
    if _v in (None, ''):
        parts.append("Minimum value breakpoint data can have = []")
    else:
        parts.append("Minimum value breakpoint data can have = " + _one(_v))
    # Breakpoint Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoint Maximum")
    if _v in (None, ''):
        parts.append("Maximum value breakpoint data can have = []")
    else:
        parts.append("Maximum value breakpoint data can have = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding Output data type = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))

