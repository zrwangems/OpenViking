# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Detection/Matched_Filter.md
"""块描述：phased.internal.SimulinkMatchedFilter（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkMatchedFilter"
TITLE = "Matched Filter"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Detection/Matched_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Matched filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Matched Filter block implements matched filtering of an input signal. Matched filtering is an FIR filtering operation with the coefficients equal to the time reversed samples of the transmitted signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Input signal M -by- N complex valued matrix"),
    ("Coeff", "input", "Matched filter coefficients M -length complex column vector"),
    ("Y", "output", "Matched filter output M -by- N complex valued matrix"),
    ("G", "output", "Matched-filter gain N -length real-valued"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of coefficients", "Source of coefficients", "Source of matched filter coefficients", "choice", "Property"),
    ("Coefficients", "Coefficients", "Matched filter coefficients [1;1]", "value", None),
    ("Spectrum window", "Spectrum window", "Window for spectrum weighting", "choice", "None"),
    ("Spectrum window range (Hz)", "Spectrum window range (Hz)", "Spectrum window coverage region [0, 1e5]", "value", None),
    ("Inherit sample rate", "Inherit sample rate", "Inherit sample rate from upstream blocks", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sample rate of the output waveform", "value", "1e6"),
    ("Sidelobe attenuation level", "Sidelobe attenuation level", "Window sidelobe attenuation level 30", "value", None),
    ("Kaiser shape parameter", "Kaiser shape parameter", "Kaiser shape parameter 0.5", "value", None),
    ("Number of constant level sidelobes", "Number of constant level sidelobes", "Number of nearly constant sidelobes in Taylor window 4", "value", None),
    ("Enable SNR gain output", "Enable SNR gain output", "Enable SNR gain output", "toggle", "off"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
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
    # Source of coefficients：选择量，按文档取值分支
    _v = _get(values, "Source of coefficients")
    if _v is None:
        parts.append("Source of matched filter coefficients = Property")
    elif _same(_v, "Property"):
        parts.append("Source of matched filter coefficients = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of matched filter coefficients = Input port")
    else:
        parts.append("Source of matched filter coefficients = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v not in (None, ''):
        parts.append("Matched filter coefficients [1;1] = " + _one(_v))
    # Spectrum window：选择量，按文档取值分支
    _v = _get(values, "Spectrum window")
    if _v is None:
        parts.append("Window for spectrum weighting = None")
    elif _same(_v, "None"):
        parts.append("Window for spectrum weighting = None")
    elif _same(_v, "Hamming"):
        parts.append("Window for spectrum weighting = Hamming")
    elif _same(_v, "Chebyshev"):
        parts.append("Window for spectrum weighting = Chebyshev")
    elif _same(_v, "Hann"):
        parts.append("Window for spectrum weighting = Hann")
    elif _same(_v, "Kaiser"):
        parts.append("Window for spectrum weighting = Kaiser")
    elif _same(_v, "Taylor"):
        parts.append("Window for spectrum weighting = Taylor")
    else:
        parts.append("Window for spectrum weighting = " + _one(_v))
    # Spectrum window range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spectrum window range (Hz)")
    if _v not in (None, ''):
        parts.append("Spectrum window coverage region [0, 1e5] = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("Inherit sample rate from upstream blocks = on")
    elif _on(_v):
        parts.append("Inherit sample rate from upstream blocks = on")
    else:
        parts.append("Inherit sample rate from upstream blocks = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of the output waveform = 1e6")
    else:
        parts.append("Sample rate of the output waveform = " + _one(_v))
    # Sidelobe attenuation level：要填值或数据，取实例值或占位符
    _v = _get(values, "Sidelobe attenuation level")
    if _v not in (None, ''):
        parts.append("Window sidelobe attenuation level 30 = " + _one(_v))
    # Kaiser shape parameter：要填值或数据，取实例值或占位符
    _v = _get(values, "Kaiser shape parameter")
    if _v not in (None, ''):
        parts.append("Kaiser shape parameter 0.5 = " + _one(_v))
    # Number of constant level sidelobes：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of constant level sidelobes")
    if _v not in (None, ''):
        parts.append("Number of nearly constant sidelobes in Taylor window 4 = " + _one(_v))
    # Enable SNR gain output：开关量，if/else 分支
    _v = _get(values, "Enable SNR gain output")
    if _v is None:
        parts.append("Enable SNR gain output = off")
    elif _on(_v):
        parts.append("Enable SNR gain output = on")
    else:
        parts.append("Enable SNR gain output = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Block simulation method Interpreted = Code Generation")
    else:
        parts.append("Block simulation method Interpreted = " + _one(_v))

