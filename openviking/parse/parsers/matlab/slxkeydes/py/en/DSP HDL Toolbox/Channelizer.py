# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP HDL Toolbox/Filtering/Channelizer.md
"""块描述：Channelizer（DSP HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Channelizer"
TITLE = "Channelizer"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/Channelizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Polyphase filter bank and fast Fourier transform"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Channelizer block separates a broadband input signal into multiple narrowband output signals. It provides hardware speed and area optimization for streaming data applications."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "Input data scalar or column vector of real or complex values"),
    ("valid", "input", "Indicates valid input data scalar"),
    ("reset", "input", "Clears internal states scalar"),
    ("data", "output", "Frequency channel output data vector"),
    ("valid", "output", "Indicates valid output data scalar"),
    ("start", "output", "Indicates first valid cycle of output frame scalar"),
    ("end", "output", "Indicates last valid cycle of output frame scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter coefficients", "Filter coefficients", "Polyphase filter coefficients", "value", "[ -0.032, 0.121, 0.318, 0.482, 0.546, 0.482, 0.318, 0.121, -0.032 ]"),
    ("Filter structure", "Filter structure", "HDL filter architecture", "choice", "Direct form transposed"),
    ("Number of frequency bands (FFT length)", "Number of frequency bands (FFT length)", "FFT length", "value", "8"),
    ("Complex multiplication", "Complex multiplication", "HDL implementation of complex multipliers", "choice", "Use 4 multipliers and 2 adders"),
    ("Output vector size", "Output vector size", "Size of output data", "choice", "Same as number of frequency bands"),
    ("Divide butterfly outputs by two", "Divide butterfly outputs by two", "FFT scaling", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "Rounding method used for internal fixed-point calculations", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Overflow handling for internal fixed-point calculations", "toggle", "off"),
    ("Coefficients", "Coefficients", "Data type of the filter coefficients", "value", "Inherit: Same word length as input"),
    ("Filter output", "Filter output", "Data type of the output of the polyphase filter", "value", "Inherit: Same word length as input"),
    ("Enable reset input port", "Enable reset input port", "Optional reset signal", "toggle", "off"),
    ("Enable start output port", "Enable start output port", "Optional control signal indicating start of data", "toggle", "off"),
    ("Enable end output port", "Enable end output port", "Optional control signal indicating end of data", "toggle", "off"),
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
    # Filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficients")
    if _v in (None, ''):
        parts.append("Polyphase filter coefficients = [ -0.032, 0.121, 0.318, 0.482, 0.546, 0.482, 0.318, 0.121, -0.032 ]")
    else:
        parts.append("Polyphase filter coefficients = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("HDL filter architecture = Direct form transposed")
    elif _same(_v, "Direct form transposed"):
        parts.append("HDL filter architecture = Direct form transposed")
    elif _same(_v, "Direct form systolic"):
        parts.append("HDL filter architecture = Direct form systolic")
    else:
        parts.append("HDL filter architecture = " + _one(_v))
    # Number of frequency bands (FFT length)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of frequency bands (FFT length)")
    if _v in (None, ''):
        parts.append("FFT length = 8")
    else:
        parts.append("FFT length = " + _one(_v))
    # Complex multiplication：选择量，按文档取值分支
    _v = _get(values, "Complex multiplication")
    if _v is None:
        parts.append("HDL implementation of complex multipliers = Use 4 multipliers and 2 adders")
    elif _same(_v, "Use 4 multipliers and 2 adders"):
        parts.append("HDL implementation of complex multipliers = Use 4 multipliers and 2 adders")
    elif _same(_v, "Use 3 multipliers and 5 adders"):
        parts.append("HDL implementation of complex multipliers = Use 3 multipliers and 5 adders")
    else:
        parts.append("HDL implementation of complex multipliers = " + _one(_v))
    # Output vector size：选择量，按文档取值分支
    _v = _get(values, "Output vector size")
    if _v is None:
        parts.append("Size of output data = Same as number of frequency bands")
    elif _same(_v, "Same as number of frequency bands"):
        parts.append("Size of output data = Same as number of frequency bands")
    elif _same(_v, "Same as input size"):
        parts.append("Size of output data = Same as input size")
    else:
        parts.append("Size of output data = " + _one(_v))
    # Divide butterfly outputs by two：开关量，if/else 分支
    _v = _get(values, "Divide butterfly outputs by two")
    if _v is None:
        parts.append("FFT scaling = on")
    elif _on(_v):
        parts.append("FFT scaling = on")
    else:
        parts.append("FFT scaling = off")
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("Rounding method used for internal fixed-point calculations = Floor")
    elif _same(_v, "Floor"):
        parts.append("Rounding method used for internal fixed-point calculations = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("Rounding method used for internal fixed-point calculations = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("Rounding method used for internal fixed-point calculations = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("Rounding method used for internal fixed-point calculations = Nearest")
    elif _same(_v, "Round"):
        parts.append("Rounding method used for internal fixed-point calculations = Round")
    elif _same(_v, "Zero"):
        parts.append("Rounding method used for internal fixed-point calculations = Zero")
    else:
        parts.append("Rounding method used for internal fixed-point calculations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Overflow handling for internal fixed-point calculations = off")
    elif _on(_v):
        parts.append("Overflow handling for internal fixed-point calculations = on")
    else:
        parts.append("Overflow handling for internal fixed-point calculations = off")
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("Data type of the filter coefficients = Inherit: Same word length as input")
    else:
        parts.append("Data type of the filter coefficients = " + _one(_v))
    # Filter output：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter output")
    if _v in (None, ''):
        parts.append("Data type of the output of the polyphase filter = Inherit: Same word length as input")
    else:
        parts.append("Data type of the output of the polyphase filter = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("Optional reset signal = off")
    elif _on(_v):
        parts.append("Optional reset signal = on")
    else:
        parts.append("Optional reset signal = off")
    # Enable start output port：开关量，if/else 分支
    _v = _get(values, "Enable start output port")
    if _v is None:
        parts.append("Optional control signal indicating start of data = off")
    elif _on(_v):
        parts.append("Optional control signal indicating start of data = on")
    else:
        parts.append("Optional control signal indicating start of data = off")
    # Enable end output port：开关量，if/else 分支
    _v = _get(values, "Enable end output port")
    if _v is None:
        parts.append("Optional control signal indicating end of data = off")
    elif _on(_v):
        parts.append("Optional control signal indicating end of data = on")
    else:
        parts.append("Optional control signal indicating end of data = off")

