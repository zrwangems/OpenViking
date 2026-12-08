# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Modulation/Digital Baseband Modulation/CPM/CPM_Demodulator_Baseband.md
"""块描述：CPM Demodulator Baseband（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CPM Demodulator Baseband"
TITLE = "CPM Demodulator Baseband"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Modulation/Digital Baseband Modulation/CPM/CPM_Demodulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Demodulate signal using CPM method and Viterbi algorithm"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CPM Demodulator Baseband block demodulates an input signal that was modulated using the continuous phase modulation (CPM) method. CPM is a modulation method with memory."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal scalar | column vector"),
    ("Out", "output", "Output signal scalar | column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("M-ary number", "M-ary number", "Modulation order", "value", "4"),
    ("Output type", "Output type", "Determines whether output consists of integers or groups of bits", "value", None),
    ("Symbol set ordering", "Symbol set ordering", "Bit mapping", "choice", "Binary"),
    ("Modulation index", "Modulation index", "Modulation index （ h i ）", "value", "0.5"),
    ("Frequency pulse shape", "Frequency pulse shape", "Type of pulse shaping", "choice", "Rectangular"),
    ("Main lobe pulse duration (symbol intervals)", "Main lobe pulse duration (symbol intervals)", "Main lobe duration", "value", "1"),
    ("Rolloff", "Rolloff", "Rolloff factor of spectral raised cosine pulse shape", "value", "0.2"),
    ("BT product", "BT product", "Product of bandwidth and symbol time of", "value", "Gaussian pulse 0.3"),
    ("Pulse length (symbol intervals)", "Pulse length (symbol intervals)", "Length of frequency pulse shape", "value", "1"),
    ("Symbol prehistory", "Symbol prehistory", "Data symbols used before the start of simulation", "value", "1"),
    ("Phase offset (rad)", "Phase offset (rad)", "Initial phase offset", "value", "0"),
    ("Samples per symbol", "Samples per symbol", "Symbol sampling rate", "value", "8"),
    ("Rate options", "Rate options", "Block processing rate", "choice", "Enforce single-rate processing"),
    ("Traceback depth", "Traceback depth", "Traceback depth for", "value", "Viterbi algorithm 16"),
    ("Output data type", "Output data type", "Output data type", "choice", "double"),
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
    # M-ary number：要填值或数据，取实例值或占位符
    _v = _get(values, "M-ary number")
    if _v in (None, ''):
        parts.append("Modulation order = 4")
    else:
        parts.append("Modulation order = " + _one(_v))
    # Output type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output type")
    if _v not in (None, ''):
        parts.append("Determines whether output consists of integers or groups of bits = " + _one(_v))
    # Symbol set ordering：选择量，按文档取值分支
    _v = _get(values, "Symbol set ordering")
    if _v is None:
        parts.append("Bit mapping = Binary")
    elif _same(_v, "Binary"):
        parts.append("Bit mapping = Binary")
    elif _same(_v, "Gray"):
        parts.append("Bit mapping = Gray")
    else:
        parts.append("Bit mapping = " + _one(_v))
    # Modulation index：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation index")
    if _v in (None, ''):
        parts.append("Modulation index （ h i ） = 0.5")
    else:
        parts.append("Modulation index （ h i ） = " + _one(_v))
    # Frequency pulse shape：选择量，按文档取值分支
    _v = _get(values, "Frequency pulse shape")
    if _v is None:
        parts.append("Type of pulse shaping = Rectangular")
    elif _same(_v, "Rectangular"):
        parts.append("Type of pulse shaping = Rectangular")
    elif _same(_v, "Raised Cosine"):
        parts.append("Type of pulse shaping = Raised Cosine")
    elif _same(_v, "Spectral Raised Cosine"):
        parts.append("Type of pulse shaping = Spectral Raised Cosine")
    elif _same(_v, "Gaussian"):
        parts.append("Type of pulse shaping = Gaussian")
    elif _same(_v, "Tamed FM"):
        parts.append("Type of pulse shaping = Tamed FM")
    else:
        parts.append("Type of pulse shaping = " + _one(_v))
    # Main lobe pulse duration (symbol intervals)：要填值或数据，取实例值或占位符
    _v = _get(values, "Main lobe pulse duration (symbol intervals)")
    if _v in (None, ''):
        parts.append("Main lobe duration = 1")
    else:
        parts.append("Main lobe duration = " + _one(_v))
    # Rolloff：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolloff")
    if _v in (None, ''):
        parts.append("Rolloff factor of spectral raised cosine pulse shape = 0.2")
    else:
        parts.append("Rolloff factor of spectral raised cosine pulse shape = " + _one(_v))
    # BT product：要填值或数据，取实例值或占位符
    _v = _get(values, "BT product")
    if _v in (None, ''):
        parts.append("Product of bandwidth and symbol time of = Gaussian pulse 0.3")
    else:
        parts.append("Product of bandwidth and symbol time of = " + _one(_v))
    # Pulse length (symbol intervals)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse length (symbol intervals)")
    if _v in (None, ''):
        parts.append("Length of frequency pulse shape = 1")
    else:
        parts.append("Length of frequency pulse shape = " + _one(_v))
    # Symbol prehistory：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol prehistory")
    if _v in (None, ''):
        parts.append("Data symbols used before the start of simulation = 1")
    else:
        parts.append("Data symbols used before the start of simulation = " + _one(_v))
    # Phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (rad)")
    if _v in (None, ''):
        parts.append("Initial phase offset = 0")
    else:
        parts.append("Initial phase offset = " + _one(_v))
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("Symbol sampling rate = 8")
    else:
        parts.append("Symbol sampling rate = " + _one(_v))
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
    # Traceback depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Traceback depth")
    if _v in (None, ''):
        parts.append("Traceback depth for = Viterbi algorithm 16")
    else:
        parts.append("Traceback depth for = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Output data type = double")
    elif _same(_v, "double"):
        parts.append("Output data type = double")
    elif _same(_v, "boolean"):
        parts.append("Output data type = boolean")
    elif _same(_v, "int8"):
        parts.append("Output data type = int8")
    elif _same(_v, "int16"):
        parts.append("Output data type = int16")
    elif _same(_v, "int32"):
        parts.append("Output data type = int32")
    else:
        parts.append("Output data type = " + _one(_v))

