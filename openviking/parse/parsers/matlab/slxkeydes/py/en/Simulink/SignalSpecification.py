# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Signal Attributes/Signal_Specification.md
"""块描述：SignalSpecification（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SignalSpecification"
TITLE = "Signal Specification"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Signal Attributes/Signal_Specification.md",
    "HDL Coder/Signal Attributes/Signal_Specification.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Specify desired dimensions, sample time, data type, numeric type, and other attributes of signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Signal Specification block allows you to specify the attributes of the signal connected to its input and output ports."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix | N-D array"),
    ("Port_1", "output", "Output signal scalar | vector | matrix | N-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Minimum", "Minimum", "Minimum value for range checking", "value", "[]"),
    ("Maximum", "Maximum", "Maximum value for range checking", "value", "[]"),
    ("Data type", "Data type", "Output data type", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Require nonvirtual bus", "Require nonvirtual bus", "Accept only nonvirtual bus signals", "toggle", "off"),
    ("Unit (e.g., m, m/s^2, N*m)", "Unit (e.g., m, m/s^2, N*m)", "Physical unit of the input signal to the block", "choice", "inherit"),
    ("Dimensions (-1 for inherited)", "Dimensions (-1 for inherited)", "Dimensions of input and output signals", "choice", "-1"),
    ("Variable-size signal", "Variable-size signal", "Allow signal to be variable-size, fixed-size, or both", "choice", "Inherit"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Time interval between samples", "value", "-1"),
    ("Signal type", "Signal type", "Complexity of signal", "choice", "auto"),
    ("Mode", "Mode", "Data type mode", "value", "Inherit"),
    ("Signedness", "Signedness", "Signed or unsigned Signed", "value", None),
    ("Data type override", "Data type override", "Specify data type override mode for this signal", "choice", "Inherit"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Scaling", "Scaling", "Method for scaling fixed-point data", "choice", "Best precision"),
    ("Fraction length", "Fraction length", "Specify fraction length for fixed-point data type", "value", "0"),
    ("Slope", "Slope", "Specify slope for the fixed-point data type", "value", "2^0"),
    ("Bias", "Bias", "Specify bias for the fixed-point data type", "value", "0"),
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
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum value for range checking = []")
    else:
        parts.append("Minimum value for range checking = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum value for range checking = []")
    else:
        parts.append("Maximum value for range checking = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: auto")
    else:
        parts.append("Output data type = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding data types = off")
    # Require nonvirtual bus：开关量，if/else 分支
    _v = _get(values, "Require nonvirtual bus")
    if _v is None:
        parts.append("Accept only nonvirtual bus signals = off")
    elif _on(_v):
        parts.append("Accept only nonvirtual bus signals = on")
    else:
        parts.append("Accept only nonvirtual bus signals = off")
    # Unit (e.g., m, m/s^2, N*m)：选择量，按文档取值分支
    _v = _get(values, "Unit (e.g., m, m/s^2, N*m)")
    if _v is None:
        parts.append("Physical unit of the input signal to the block = inherit")
    elif _same(_v, "inherit"):
        parts.append("Physical unit of the input signal to the block = inherit")
    else:
        parts.append("Physical unit of the input signal to the block = " + _one(_v))
    # Dimensions (-1 for inherited)：选择量，按文档取值分支
    _v = _get(values, "Dimensions (-1 for inherited)")
    if _v is None:
        parts.append("Dimensions of input and output signals = -1")
    elif _same(_v, "-1"):
        parts.append("Dimensions of input and output signals = -1")
    elif _same(_v, "n"):
        parts.append("Dimensions of input and output signals = n")
    elif _same(_v, "[m n]"):
        parts.append("Dimensions of input and output signals = [m n]")
    else:
        parts.append("Dimensions of input and output signals = " + _one(_v))
    # Variable-size signal：选择量，按文档取值分支
    _v = _get(values, "Variable-size signal")
    if _v is None:
        parts.append("Allow signal to be variable-size, fixed-size, or both = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Allow signal to be variable-size, fixed-size, or both = Inherit")
    elif _same(_v, "No"):
        parts.append("Allow signal to be variable-size, fixed-size, or both = No")
    elif _same(_v, "Yes"):
        parts.append("Allow signal to be variable-size, fixed-size, or both = Yes")
    else:
        parts.append("Allow signal to be variable-size, fixed-size, or both = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Time interval between samples = -1")
    else:
        parts.append("Time interval between samples = " + _one(_v))
    # Signal type：选择量，按文档取值分支
    _v = _get(values, "Signal type")
    if _v is None:
        parts.append("Complexity of signal = auto")
    elif _same(_v, "auto"):
        parts.append("Complexity of signal = auto")
    elif _same(_v, "real"):
        parts.append("Complexity of signal = real")
    elif _same(_v, "complex"):
        parts.append("Complexity of signal = complex")
    else:
        parts.append("Complexity of signal = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("Data type mode = Inherit")
    else:
        parts.append("Data type mode = " + _one(_v))
    # Signedness：要填值或数据，取实例值或占位符
    _v = _get(values, "Signedness")
    if _v not in (None, ''):
        parts.append("Signed or unsigned Signed = " + _one(_v))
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
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of the word that holds the quantized integer = 16")
    else:
        parts.append("Bit size of the word that holds the quantized integer = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Binary point"):
        parts.append("Method for scaling fixed-point data = Binary point")
    elif _same(_v, "Slope and bias"):
        parts.append("Method for scaling fixed-point data = Slope and bias")
    else:
        parts.append("Method for scaling fixed-point data = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Specify fraction length for fixed-point data type = 0")
    else:
        parts.append("Specify fraction length for fixed-point data type = " + _one(_v))
    # Slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("Specify slope for the fixed-point data type = 2^0")
    else:
        parts.append("Specify slope for the fixed-point data type = " + _one(_v))
    # Bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v in (None, ''):
        parts.append("Specify bias for the fixed-point data type = 0")
    else:
        parts.append("Specify bias for the fixed-point data type = " + _one(_v))

