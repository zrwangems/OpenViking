# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Operations/Constant_Ramp.md
"""块描述：Constant Ramp（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Constant Ramp"
TITLE = "Constant Ramp"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Constant_Ramp.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate ramp signal with length based on input dimensions"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Constant Ramp block generates the constant ramp signal where m is the slope specified by the scalar Slope parameter, and b is the y-intercept specified by the scalar Offset parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix | N-D array"),
    ("Port_1", "output", "Output signal vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Ramp length equals number of", "Ramp length equals number of", "Dimension used to determine ramp length", "choice", "Rows"),
    ("Dimension", "Dimension", "Dimension that determines length of output ramp", "value", "1"),
    ("Slope", "Slope", "Slope of the ramp", "value", "1"),
    ("Offset", "Offset", "y -intercept of the ramp", "value", "0"),
    ("Output data type", "Output data type", "Output data type", "value", "Inherit: Same as input"),
    ("Mode", "Mode", "Data type mode", "value", "Inherit"),
    ("Signedness", "Signedness", "Signedness of fixed-point data", "choice", "Signed"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Scaling", "Scaling", "Method for scaling fixed-point data", "choice", "Best precision"),
    ("Data type override", "Data type override", "Data type override mode", "choice", "Inherit"),
    ("Fraction length", "Fraction length", "Fraction length for fixed-point data type", "value", "0"),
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
    # Ramp length equals number of：选择量，按文档取值分支
    _v = _get(values, "Ramp length equals number of")
    if _v is None:
        parts.append("Dimension used to determine ramp length = Rows")
    elif _same(_v, "Rows"):
        parts.append("Dimension used to determine ramp length = Rows")
    elif _same(_v, "Columns"):
        parts.append("Dimension used to determine ramp length = Columns")
    elif _same(_v, "Elements in specified dimension"):
        parts.append("Dimension used to determine ramp length = Elements in specified dimension")
    else:
        parts.append("Dimension used to determine ramp length = " + _one(_v))
    # Dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension")
    if _v in (None, ''):
        parts.append("Dimension that determines length of output ramp = 1")
    else:
        parts.append("Dimension that determines length of output ramp = " + _one(_v))
    # Slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("Slope of the ramp = 1")
    else:
        parts.append("Slope of the ramp = " + _one(_v))
    # Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset")
    if _v in (None, ''):
        parts.append("y -intercept of the ramp = 0")
    else:
        parts.append("y -intercept of the ramp = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: Same as input")
    else:
        parts.append("Output data type = " + _one(_v))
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
    else:
        parts.append("Method for scaling fixed-point data = " + _one(_v))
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
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Fraction length for fixed-point data type = 0")
    else:
        parts.append("Fraction length for fixed-point data type = " + _one(_v))

