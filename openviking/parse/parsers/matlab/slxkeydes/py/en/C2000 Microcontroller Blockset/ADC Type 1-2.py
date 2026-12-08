# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C280x/ADC.md
"""块描述：ADC Type 1-2（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ADC Type 1-2"
TITLE = "ADC"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C280x/ADC.md",
    "C2000 Microcontroller Blockset/C2833x/ADC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Analog-to-digital converter (ADC)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The ADC block configures the ADC to perform analog-to-digital conversion of signals connected to the selected ADC input pins."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "ADC data vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Module", "Module", "Select module to use", "choice", "A"),
    ("Conversion mode", "Conversion mode", "Select conversion type", "choice", "Sequential"),
    ("Start of conversion", "Start of conversion", "Select start of conversion", "choice", "Software"),
    ("Sample time", "Sample time", "Interval at which block reads data 0.1", "value", None),
    ("Data type", "Data type", "Select the output data type", "value", "uint16"),
    ("Post interrupt at end of conversion", "Post interrupt at end of conversion", "Enable to post an asynchronous interrupt", "toggle", "Off"),
    ("Use DMA (with C28x3x)", "Use DMA (with C28x3x)", "Enable to post an asynchronous interrupt", "toggle", "Off"),
    ("Conversions no. #", "Conversions no. #", "Select ADC channel for each conversion number ADCINA# and", "choice", "ADCINB#"),
    ("Use multiple output ports", "Use multiple output ports", "Enable to output multiple ports", "toggle", "on"),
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
    # Module：选择量，按文档取值分支
    _v = _get(values, "Module")
    if _v is None:
        parts.append("Select module to use = A")
    elif _same(_v, "A"):
        parts.append("Select module to use = A")
    elif _same(_v, "B"):
        parts.append("Select module to use = B")
    elif _same(_v, "A and B"):
        parts.append("Select module to use = A and B")
    else:
        parts.append("Select module to use = " + _one(_v))
    # Conversion mode：选择量，按文档取值分支
    _v = _get(values, "Conversion mode")
    if _v is None:
        parts.append("Select conversion type = Sequential")
    elif _same(_v, "Sequential"):
        parts.append("Select conversion type = Sequential")
    elif _same(_v, "Simultaneous"):
        parts.append("Select conversion type = Simultaneous")
    else:
        parts.append("Select conversion type = " + _one(_v))
    # Start of conversion：选择量，按文档取值分支
    _v = _get(values, "Start of conversion")
    if _v is None:
        parts.append("Select start of conversion = Software")
    elif _same(_v, "Software"):
        parts.append("Select start of conversion = Software")
    elif _same(_v, "ePWMxA"):
        parts.append("Select start of conversion = ePWMxA")
    elif _same(_v, "ePWMxB"):
        parts.append("Select start of conversion = ePWMxB")
    elif _same(_v, "XINT1_ADCSOC"):
        parts.append("Select start of conversion = XINT1_ADCSOC")
    else:
        parts.append("Select start of conversion = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("Interval at which block reads data 0.1 = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Select the output data type = uint16")
    else:
        parts.append("Select the output data type = " + _one(_v))
    # Post interrupt at end of conversion：开关量，if/else 分支
    _v = _get(values, "Post interrupt at end of conversion")
    if _v is None:
        parts.append("Enable to post an asynchronous interrupt = off")
    elif _on(_v):
        parts.append("Enable to post an asynchronous interrupt = on")
    else:
        parts.append("Enable to post an asynchronous interrupt = off")
    # Use DMA (with C28x3x)：开关量，if/else 分支
    _v = _get(values, "Use DMA (with C28x3x)")
    if _v is None:
        parts.append("Enable to post an asynchronous interrupt = off")
    elif _on(_v):
        parts.append("Enable to post an asynchronous interrupt = on")
    else:
        parts.append("Enable to post an asynchronous interrupt = off")
    # Conversions no. #：选择量，按文档取值分支
    _v = _get(values, "Conversions no. #")
    if _v is None:
        parts.append("Select ADC channel for each conversion number ADCINA# and = ADCINB#")
    elif _same(_v, "ADCINB#"):
        parts.append("Select ADC channel for each conversion number ADCINA# and = ADCINB#")
    elif _same(_v, "ADCINA#"):
        parts.append("Select ADC channel for each conversion number ADCINA# and = ADCINA#")
    else:
        parts.append("Select ADC channel for each conversion number ADCINA# and = " + _one(_v))
    # Use multiple output ports：开关量，if/else 分支
    _v = _get(values, "Use multiple output ports")
    if _v is None:
        parts.append("Enable to output multiple ports = on")
    elif _on(_v):
        parts.append("Enable to output multiple ports = on")
    else:
        parts.append("Enable to output multiple ports = off")

