# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Comm Filters/Ideal_Rectangular_Pulse_Filter.md
"""块描述：Ideal Rectangular Pulse Filter（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Ideal Rectangular Pulse Filter"
TITLE = "Ideal Rectangular Pulse Filter"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Comm Filters/Ideal_Rectangular_Pulse_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Shape input signal using ideal rectangular pulses"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Ideal Rectangular Pulse Filter block upsamples and shapes the input signal using rectangular pulses. After replicating input samples, the block can also normalize the output signal and apply a linear amplitude gain."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal scalar | column vector | matrix"),
    ("Out", "output", "Output signal column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Pulse length (number of samples)", "Pulse length (number of samples)", "Pulse length", "value", "8"),
    ("Pulse delay (number of samples)", "Pulse delay (number of samples)", "Pulse delay", "value", "0"),
    ("Input processing", "Input processing", "Input processing control Columns as channels", "choice", "(frame based)"),
    ("Rate options", "Rate options", "Block processing rate", "choice", "Enforce single-rate processing"),
    ("Normalize output signal", "Normalize output signal", "Option to normalize output signal", "toggle", "off"),
    ("Normalization method", "Normalization method", "Normalization method", "choice", "Sum of samples"),
    ("Linear amplitude gain", "Linear amplitude gain", "Linear gain", "value", "1"),
    ("Rounding mode", "Rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Overflow mode for fixed-point operations", "toggle", "off"),
    ("Coefficients", "Coefficients", "Coefficient data type", "choice", "Inherit: Same word length as input"),
    ("Product output", "Product output", "Product output data type", "choice", "Inherit: Inherit via internal rule"),
    ("Accumulator", "Accumulator", "Accumulator data type", "choice", "Inherit via internal rule"),
    ("Output", "Output", "Output data type", "choice", "Inherit: Same as accumulator"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Pulse length (number of samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse length (number of samples)")
    if _v in (None, ''):
        parts.append("Pulse length = 8")
    else:
        parts.append("Pulse length = " + _one(_v))
    # Pulse delay (number of samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse delay (number of samples)")
    if _v in (None, ''):
        parts.append("Pulse delay = 0")
    else:
        parts.append("Pulse delay = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Input processing control Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Input processing control Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Input processing control Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Input processing control Columns as channels = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("Block processing rate = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("Block processing rate = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("Block processing rate = Allow multirate processing")
    else:
        parts.append("Block processing rate = " + _one(_v))
    # Normalize output signal：开关量，if/else 分支
    _v = _get(values, "Normalize output signal")
    if _v is None:
        parts.append("Option to normalize output signal = off")
    elif _on(_v):
        parts.append("Option to normalize output signal = on")
    else:
        parts.append("Option to normalize output signal = off")
    # Normalization method：选择量，按文档取值分支
    _v = _get(values, "Normalization method")
    if _v is None:
        parts.append("Normalization method = Sum of samples")
    elif _same(_v, "Sum of samples"):
        parts.append("Normalization method = Sum of samples")
    elif _same(_v, "Energy per pulse"):
        parts.append("Normalization method = Energy per pulse")
    else:
        parts.append("Normalization method = " + _one(_v))
    # Linear amplitude gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear amplitude gain")
    if _v in (None, ''):
        parts.append("Linear gain = 1")
    else:
        parts.append("Linear gain = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Overflow mode for fixed-point operations = off")
    elif _on(_v):
        parts.append("Overflow mode for fixed-point operations = on")
    else:
        parts.append("Overflow mode for fixed-point operations = off")
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("Coefficient data type = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("Coefficient data type = Inherit: Same word length as input")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Coefficient data type = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Coefficient data type = fixdt(1,16,0)")
    else:
        parts.append("Coefficient data type = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Product output data type = Inherit: Same as input")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Product output data type = fixdt(1,16,0)")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator data type = Inherit via internal rule")
    elif _same(_v, "Inherit via internal rule"):
        parts.append("Accumulator data type = Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Accumulator data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Accumulator data type = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Accumulator data type = fixdt(1,16,0)")
    else:
        parts.append("Accumulator data type = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output data type = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Output data type = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Output data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Output data type = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Output data type = fixdt(1,16,0)")
    else:
        parts.append("Output data type = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

