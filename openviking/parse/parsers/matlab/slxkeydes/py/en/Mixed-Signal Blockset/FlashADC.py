# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/ADC/Architectures/Flash_ADC.md
"""块描述：FlashADC（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FlashADC"
TITLE = "Flash ADC"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/ADC/Architectures/Flash_ADC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "N-bit ADC with flash architecture"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "An N-bit flash ADC comprises of a resistive ladder that contains 2*N* resistors and 2*N*-1 comparators. The reference voltage of each comparator is 1 least significant bit (LSB) higher than the one below it in the ladder."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("analog", "input", "Analog input signal scalar"),
    ("start", "input", "External clock to start conversion scalar"),
    ("digital", "output", "Converted digital output signal scalar"),
    ("ready", "output", "Determines whether analog to digital conversion is complete scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of bits", "Number of bits", "Number of physical output bits", "value", "10"),
    ("Input range (V)", "Input range (V)", "ADC dynamic range", "value", "[-1 1]"),
    ("Use external start clock", "Use external start clock", "Connect to external start conversion clock", "toggle", "on"),
    ("Conversion start frequency (Hz)", "Conversion start frequency (Hz)", "Frequency of internal start conversion clock", "value", "1e6"),
    ("RMS aperture jitter (s)", "RMS aperture jitter (s)", "RMS aperture jitter added to the start conversion clock", "value", "1e-12"),
    ("Edge trigger type", "Edge trigger type", "Clock edge type that triggers the output update", "choice", "Rising edge"),
    ("Match input scale", "Match input scale", "Inherit output polarity and data type from input", "toggle", "off"),
    ("Output polarity", "Output polarity", "Defines ADC output polarity", "choice", "Auto"),
    ("Output data type", "Output data type", "Defines ADC output data type", "value", "fixdt(1,Nbits)"),
    ("Simulate using", "Simulate using", "Define how to simulate ADC", "choice", "Simulink blocks"),
    ("Enable Linearity Impairments", "Enable Linearity Impairments", "Enable linearity impairments in ADC simulation", "toggle", "off"),
    ("Offset error", "Offset error", "Shifts quantization steps by specific value 3", "value", "LSB"),
    ("Gain error", "Gain error", "Error on slope of ADC transfer curve 2", "value", "LSB"),
    ("Missing codes", "Missing codes", "Position of the failed comparators", "value", "[]"),
    ("Enable Timing Impairments", "Enable Timing Impairments", "Enable timing impairments in ADC simulation", "toggle", "off"),
    ("Conversion delay (s)", "Conversion delay (s)", "Latency of", "value", "ADC 0"),
    ("Enable increased buffer size", "Enable increased buffer size", "Enable increased buffer size", "toggle", "off"),
    ("Buffer size", "Buffer size", "Number of extra buffer filters", "value", "100"),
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
    # Number of bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits")
    if _v in (None, ''):
        parts.append("Number of physical output bits = 10")
    else:
        parts.append("Number of physical output bits = " + _one(_v))
    # Input range (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input range (V)")
    if _v in (None, ''):
        parts.append("ADC dynamic range = [-1 1]")
    else:
        parts.append("ADC dynamic range = " + _one(_v))
    # Use external start clock：开关量，if/else 分支
    _v = _get(values, "Use external start clock")
    if _v is None:
        parts.append("Connect to external start conversion clock = on")
    elif _on(_v):
        parts.append("Connect to external start conversion clock = on")
    else:
        parts.append("Connect to external start conversion clock = off")
    # Conversion start frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Conversion start frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency of internal start conversion clock = 1e6")
    else:
        parts.append("Frequency of internal start conversion clock = " + _one(_v))
    # RMS aperture jitter (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "RMS aperture jitter (s)")
    if _v in (None, ''):
        parts.append("RMS aperture jitter added to the start conversion clock = 1e-12")
    else:
        parts.append("RMS aperture jitter added to the start conversion clock = " + _one(_v))
    # Edge trigger type：选择量，按文档取值分支
    _v = _get(values, "Edge trigger type")
    if _v is None:
        parts.append("Clock edge type that triggers the output update = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("Clock edge type that triggers the output update = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Clock edge type that triggers the output update = Falling edge")
    elif _same(_v, "Either edge"):
        parts.append("Clock edge type that triggers the output update = Either edge")
    else:
        parts.append("Clock edge type that triggers the output update = " + _one(_v))
    # Match input scale：开关量，if/else 分支
    _v = _get(values, "Match input scale")
    if _v is None:
        parts.append("Inherit output polarity and data type from input = off")
    elif _on(_v):
        parts.append("Inherit output polarity and data type from input = on")
    else:
        parts.append("Inherit output polarity and data type from input = off")
    # Output polarity：选择量，按文档取值分支
    _v = _get(values, "Output polarity")
    if _v is None:
        parts.append("Defines ADC output polarity = Auto")
    elif _same(_v, "Auto"):
        parts.append("Defines ADC output polarity = Auto")
    elif _same(_v, "Bipolar"):
        parts.append("Defines ADC output polarity = Bipolar")
    elif _same(_v, "Unipolar"):
        parts.append("Defines ADC output polarity = Unipolar")
    else:
        parts.append("Defines ADC output polarity = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Defines ADC output data type = fixdt(1,Nbits)")
    else:
        parts.append("Defines ADC output data type = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Define how to simulate ADC = Simulink blocks")
    elif _same(_v, "Simulink blocks"):
        parts.append("Define how to simulate ADC = Simulink blocks")
    elif _same(_v, "System object (interpreted)"):
        parts.append("Define how to simulate ADC = System object (interpreted)")
    elif _same(_v, "System object (code generation)"):
        parts.append("Define how to simulate ADC = System object (code generation)")
    else:
        parts.append("Define how to simulate ADC = " + _one(_v))
    # Enable Linearity Impairments：开关量，if/else 分支
    _v = _get(values, "Enable Linearity Impairments")
    if _v is None:
        parts.append("Enable linearity impairments in ADC simulation = off")
    elif _on(_v):
        parts.append("Enable linearity impairments in ADC simulation = on")
    else:
        parts.append("Enable linearity impairments in ADC simulation = off")
    # Offset error：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset error")
    if _v in (None, ''):
        parts.append("Shifts quantization steps by specific value 3 = LSB")
    else:
        parts.append("Shifts quantization steps by specific value 3 = " + _one(_v))
    # Gain error：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain error")
    if _v in (None, ''):
        parts.append("Error on slope of ADC transfer curve 2 = LSB")
    else:
        parts.append("Error on slope of ADC transfer curve 2 = " + _one(_v))
    # Missing codes：要填值或数据，取实例值或占位符
    _v = _get(values, "Missing codes")
    if _v in (None, ''):
        parts.append("Position of the failed comparators = []")
    else:
        parts.append("Position of the failed comparators = " + _one(_v))
    # Enable Timing Impairments：开关量，if/else 分支
    _v = _get(values, "Enable Timing Impairments")
    if _v is None:
        parts.append("Enable timing impairments in ADC simulation = off")
    elif _on(_v):
        parts.append("Enable timing impairments in ADC simulation = on")
    else:
        parts.append("Enable timing impairments in ADC simulation = off")
    # Conversion delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Conversion delay (s)")
    if _v in (None, ''):
        parts.append("Latency of = ADC 0")
    else:
        parts.append("Latency of = " + _one(_v))
    # Enable increased buffer size：开关量，if/else 分支
    _v = _get(values, "Enable increased buffer size")
    if _v is None:
        parts.append("Enable increased buffer size = off")
    elif _on(_v):
        parts.append("Enable increased buffer size = on")
    else:
        parts.append("Enable increased buffer size = off")
    # Buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size")
    if _v in (None, ''):
        parts.append("Number of extra buffer filters = 100")
    else:
        parts.append("Number of extra buffer filters = " + _one(_v))

