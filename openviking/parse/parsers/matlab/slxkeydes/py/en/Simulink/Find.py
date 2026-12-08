# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Math Operations/Find_Nonzero_Elements.md
"""块描述：Find（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Find"
TITLE = "Find Nonzero Elements"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Math Operations/Find_Nonzero_Elements.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Find nonzero elements in array"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Find Nonzero Elements block locates all nonzero elements of the input signal and returns the linear indices of those elements."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix | N-D array"),
    ("Port_1", "output", "Indices of nonzero elements variable-size signal"),
    ("Port_2", "output", "Values of nonzero elements variable-size signal"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Index output format", "Index output format", "Format for indices of nonzero elements", "choice", "Linear indices"),
    ("Number of input dimensions", "Number of input dimensions", "Number of dimensions for the input signal", "value", "1"),
    ("Index mode", "Index mode", "Specify zero- or one-based indexing", "choice", "Zero-based"),
    ("Show output port for nonzero input values", "Show output port for nonzero input values", "Enable output port for nonzero values", "toggle", "off"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Output data type", "Output data type", "Output data type", "value", "Inherit: Inherit via internal rule"),
    ("Mode", "Mode", "Select data type mode", "choice", "Inherit"),
    ("Data type override", "Data type override", "Specify data type override mode for this signal", "choice", "Inherit"),
    ("Signedness", "Signedness", "Specify signed or unsigned", "choice", "Signed"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Scaling", "Scaling", "Method for scaling your fixed-point data Integer", "value", None),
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
    # Index output format：选择量，按文档取值分支
    _v = _get(values, "Index output format")
    if _v is None:
        parts.append("Format for indices of nonzero elements = Linear indices")
    elif _same(_v, "Linear indices"):
        parts.append("Format for indices of nonzero elements = Linear indices")
    elif _same(_v, "Subscripts"):
        parts.append("Format for indices of nonzero elements = Subscripts")
    else:
        parts.append("Format for indices of nonzero elements = " + _one(_v))
    # Number of input dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input dimensions")
    if _v in (None, ''):
        parts.append("Number of dimensions for the input signal = 1")
    else:
        parts.append("Number of dimensions for the input signal = " + _one(_v))
    # Index mode：选择量，按文档取值分支
    _v = _get(values, "Index mode")
    if _v is None:
        parts.append("Specify zero- or one-based indexing = Zero-based")
    elif _same(_v, "Zero-based"):
        parts.append("Specify zero- or one-based indexing = Zero-based")
    elif _same(_v, "One-based"):
        parts.append("Specify zero- or one-based indexing = One-based")
    else:
        parts.append("Specify zero- or one-based indexing = " + _one(_v))
    # Show output port for nonzero input values：开关量，if/else 分支
    _v = _get(values, "Show output port for nonzero input values")
    if _v is None:
        parts.append("Enable output port for nonzero values = off")
    elif _on(_v):
        parts.append("Enable output port for nonzero values = on")
    else:
        parts.append("Enable output port for nonzero values = off")
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: Inherit via internal rule")
    else:
        parts.append("Output data type = " + _one(_v))
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("Select data type mode = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Select data type mode = Inherit")
    elif _same(_v, "Built in"):
        parts.append("Select data type mode = Built in")
    elif _same(_v, "Fixed Point"):
        parts.append("Select data type mode = Fixed Point")
    else:
        parts.append("Select data type mode = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Off"):
        parts.append("Specify data type override mode for this signal = Off")
    else:
        parts.append("Specify data type override mode for this signal = " + _one(_v))
    # Signedness：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("Specify signed or unsigned = Signed")
    elif _same(_v, "Signed"):
        parts.append("Specify signed or unsigned = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("Specify signed or unsigned = Unsigned")
    else:
        parts.append("Specify signed or unsigned = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of the word that holds the quantized integer = 16")
    else:
        parts.append("Bit size of the word that holds the quantized integer = " + _one(_v))
    # Scaling：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling")
    if _v not in (None, ''):
        parts.append("Method for scaling your fixed-point data Integer = " + _one(_v))

