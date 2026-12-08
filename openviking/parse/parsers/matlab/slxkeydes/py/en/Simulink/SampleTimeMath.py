# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Math Operations/Weighted_Sample_Time_Math.md
"""块描述：SampleTimeMath（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SampleTimeMath"
TITLE = "Weighted Sample Time Math"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Math Operations/Weighted_Sample_Time_Math.md",
    "Simulink/Signal Attributes/Weighted_Sample_Time.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Support calculations involving sample time"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Weighted Sample Time block outputs a weighted sample time, weighted sample rate, or mathematically adjusted weighted sample time, depending on settings of the Operation and Weight value parameters and the execution context of th…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix"),
    ("Port_1", "output", "Output signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operation", "Operation", "Math operation", "choice", "+"),
    ("Weight value", "Weight value", "Weight for sample time", "value", "1.0"),
    ("Implement using", "Implement using", "Method for adjusting sample time Online", "choice", "Calculations"),
    ("Output data type", "Output data type", "Data type of output signal", "value", "Inherit: Inherit via internal rule"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Mode", "Mode", "Data type mode", "value", "Inherit"),
    ("Signedness", "Signedness", "Signedness of fixed-point data", "choice", "Signed"),
    ("Scaling", "Scaling", "Method for scaling fixed-point data", "choice", "Best precision"),
    ("Word length", "Word length", "Bit size of word that holds quantized integer", "value", "16"),
    ("Fraction length", "Fraction length", "Fraction length for fixed-point data type", "value", "0"),
    ("Slope", "Slope", "Specify slope for the fixed-point data type", "value", "2^0"),
    ("Bias", "Bias", "Specify bias for the fixed-point data type", "value", "0"),
    ("Data type override", "Data type override", "Data type override mode", "choice", "Inherit"),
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
    # Operation：选择量，按文档取值分支
    _v = _get(values, "Operation")
    if _v is None:
        parts.append("Math operation = +")
    elif _same(_v, "+"):
        parts.append("Math operation = +")
    elif _same(_v, "-"):
        parts.append("Math operation = -")
    elif _same(_v, "*"):
        parts.append("Math operation = *")
    elif _same(_v, "/"):
        parts.append("Math operation = /")
    elif _same(_v, "Ts Only"):
        parts.append("Math operation = Ts Only")
    elif _same(_v, "1/Ts Only"):
        parts.append("Math operation = 1/Ts Only")
    else:
        parts.append("Math operation = " + _one(_v))
    # Weight value：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight value")
    if _v in (None, ''):
        parts.append("Weight for sample time = 1.0")
    else:
        parts.append("Weight for sample time = " + _one(_v))
    # Implement using：选择量，按文档取值分支
    _v = _get(values, "Implement using")
    if _v is None:
        parts.append("Method for adjusting sample time Online = Calculations")
    elif _same(_v, "Calculations"):
        parts.append("Method for adjusting sample time Online = Calculations")
    elif _same(_v, "Offline Scaling Adjustment"):
        parts.append("Method for adjusting sample time Online = Offline Scaling Adjustment")
    else:
        parts.append("Method for adjusting sample time Online = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Data type of output signal = Inherit: Inherit via internal rule")
    else:
        parts.append("Data type of output signal = " + _one(_v))
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("Data type mode = Inherit")
    else:
        parts.append("Data type mode = " + _one(_v))
    # Signedness：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("Signedness of fixed-point data = Signed")
    elif _same(_v, "Signed"):
        parts.append("Signedness of fixed-point data = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("Signedness of fixed-point data = Unsigned")
    else:
        parts.append("Signedness of fixed-point data = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Binary point"):
        parts.append("Method for scaling fixed-point data = Binary point")
    else:
        parts.append("Method for scaling fixed-point data = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of word that holds quantized integer = 16")
    else:
        parts.append("Bit size of word that holds quantized integer = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Fraction length for fixed-point data type = 0")
    else:
        parts.append("Fraction length for fixed-point data type = " + _one(_v))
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
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("Data type override mode = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Data type override mode = Inherit")
    elif _same(_v, "Off"):
        parts.append("Data type override mode = Off")
    else:
        parts.append("Data type override mode = " + _one(_v))

