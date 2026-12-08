# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Feature Extractors/Wavelet_Scattering.md
"""块描述：waveletscattering（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "waveletscattering"
TITLE = "Wavelet Scattering"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Feature Extractors/Wavelet_Scattering.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model wavelet scattering network in Simulink"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Wavelet Scattering block creates a framework for wavelet time scattering in the Simulink® environment."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Input signal vector | matrix"),
    ("Output", "output", "Output signal matrix | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal length (samples)", "Signal length (samples)", "Signal length in samples", "value", "1024"),
    ("Overlap length (Samples)", "Overlap length (Samples)", "Overlap length in samples", "value", "0"),
    ("Specify sample rate", "Specify sample rate", "Specify sample rate", "toggle", "off"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sample rate", "value", "16e3"),
    ("Invariance scale (samples)", "Invariance scale (samples)", "Scattering transform invariance scale in samples", "value", "512"),
    ("Invariance scale (s)", "Invariance scale (s)", "Scattering transform invariance scale in seconds", "value", "0.032"),
    ("Quality factors", "Quality factors", "Quality factors for scattering filter banks", "value", "[ 8, 1 ]"),
    ("Reduce the number of scattering paths", "Reduce the number of scattering paths", "Optimize scattering transform", "toggle", "off"),
    ("Oversampling factor", "Oversampling factor", "Oversampling factor", "value", "0"),
    ("Boundary signal extension", "Boundary signal extension", "Signal extension method", "choice", "periodic"),
    ("Include zeroth-order coefficients", "Include zeroth-order coefficients", "Include zeroth-order coefficients", "toggle", "off"),
    ("Normalization", "Normalization", "Coefficient normalization", "choice", "none"),
    ("Transform", "Transform", "Transformation on coefficients", "choice", "none"),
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
    # Signal length (samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal length (samples)")
    if _v in (None, ''):
        parts.append("Signal length in samples = 1024")
    else:
        parts.append("Signal length in samples = " + _one(_v))
    # Overlap length (Samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap length (Samples)")
    if _v in (None, ''):
        parts.append("Overlap length in samples = 0")
    else:
        parts.append("Overlap length in samples = " + _one(_v))
    # Specify sample rate：开关量，if/else 分支
    _v = _get(values, "Specify sample rate")
    if _v is None:
        parts.append("Specify sample rate = off")
    elif _on(_v):
        parts.append("Specify sample rate = on")
    else:
        parts.append("Specify sample rate = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate = 16e3")
    else:
        parts.append("Sample rate = " + _one(_v))
    # Invariance scale (samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Invariance scale (samples)")
    if _v in (None, ''):
        parts.append("Scattering transform invariance scale in samples = 512")
    else:
        parts.append("Scattering transform invariance scale in samples = " + _one(_v))
    # Invariance scale (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Invariance scale (s)")
    if _v in (None, ''):
        parts.append("Scattering transform invariance scale in seconds = 0.032")
    else:
        parts.append("Scattering transform invariance scale in seconds = " + _one(_v))
    # Quality factors：要填值或数据，取实例值或占位符
    _v = _get(values, "Quality factors")
    if _v in (None, ''):
        parts.append("Quality factors for scattering filter banks = [ 8, 1 ]")
    else:
        parts.append("Quality factors for scattering filter banks = " + _one(_v))
    # Reduce the number of scattering paths：开关量，if/else 分支
    _v = _get(values, "Reduce the number of scattering paths")
    if _v is None:
        parts.append("Optimize scattering transform = off")
    elif _on(_v):
        parts.append("Optimize scattering transform = on")
    else:
        parts.append("Optimize scattering transform = off")
    # Oversampling factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Oversampling factor")
    if _v in (None, ''):
        parts.append("Oversampling factor = 0")
    else:
        parts.append("Oversampling factor = " + _one(_v))
    # Boundary signal extension：选择量，按文档取值分支
    _v = _get(values, "Boundary signal extension")
    if _v is None:
        parts.append("Signal extension method = periodic")
    elif _same(_v, "periodic"):
        parts.append("Signal extension method = periodic")
    elif _same(_v, "reflection"):
        parts.append("Signal extension method = reflection")
    else:
        parts.append("Signal extension method = " + _one(_v))
    # Include zeroth-order coefficients：开关量，if/else 分支
    _v = _get(values, "Include zeroth-order coefficients")
    if _v is None:
        parts.append("Include zeroth-order coefficients = off")
    elif _on(_v):
        parts.append("Include zeroth-order coefficients = on")
    else:
        parts.append("Include zeroth-order coefficients = off")
    # Normalization：选择量，按文档取值分支
    _v = _get(values, "Normalization")
    if _v is None:
        parts.append("Coefficient normalization = none")
    elif _same(_v, "none"):
        parts.append("Coefficient normalization = none")
    elif _same(_v, "parent"):
        parts.append("Coefficient normalization = parent")
    else:
        parts.append("Coefficient normalization = " + _one(_v))
    # Transform：选择量，按文档取值分支
    _v = _get(values, "Transform")
    if _v is None:
        parts.append("Transformation on coefficients = none")
    elif _same(_v, "none"):
        parts.append("Transformation on coefficients = none")
    elif _same(_v, "log"):
        parts.append("Transformation on coefficients = log")
    else:
        parts.append("Transformation on coefficients = " + _one(_v))

