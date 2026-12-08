# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Audio Toolbox/Features/Gammatone_Filter_Bank.md
"""块描述：audio.simulink.GammatoneFilterBank（Audio Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.GammatoneFilterBank"
TITLE = "Gammatone Filter Bank"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Audio Toolbox/Features/Gammatone_Filter_Bank.md",
    "Audio Toolbox/Filters/Gammatone_Filter_Bank.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Extract mel-frequency cepstral coefficients from audio"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The MFCC block extracts feature vectors containing the mel-frequency cepstral coefficients (MFCCs), as well as their delta and delta-delta features, from the audio input signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Audio input column vector | matrix"),
    ("Port_1", "output", "MFCC features matrix | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Window", "Window", "Analysis window", "value", "hamming(1024,'periodic')"),
    ("Overlap length", "Overlap length", "Number of overlapping samples between adjacent windows", "value", "512"),
    ("Number of cepstral coefficients", "Number of cepstral coefficients", "Number of cepstral coefficients in each feature vector", "value", "13"),
    ("Rectification", "Rectification", "Type of nonlinear rectification", "choice", "Logarithm"),
    ("Append delta", "Append delta", "Append delta of MFCCs to feature vectors", "toggle", "on"),
    ("Append delta-delta", "Append delta-delta", "Append delta-delta of MFCCs to feature vectors", "toggle", "on"),
    ("Delta window length", "Delta window length", "Number of coefficients for calculating delta and delta-delta", "value", "9"),
    ("Number of feature vectors", "Number of feature vectors", "Number of", "value", "MFCC feature vectors in output 1"),
    ("Number of overlapped feature vectors", "Number of overlapped feature vectors", "Number of feature vectors overlapped in output", "value", "0"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "Specify source of input sample rate", "toggle", "off"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "Sample rate of input", "value", "44.1e3"),
    ("Number of bands", "Number of bands", "Number of bands in mel filter bank", "value", "32"),
    ("Auto-determine frequency range", "Auto-determine frequency range", "Automatically determine frequency range", "toggle", "on"),
    ("Frequency range (Hz)", "Frequency range (Hz)", "Frequency range of mel filter bank", "value", "[0,22050]"),
    ("Filter bank design domain", "Filter bank design domain", "Design domain of mel filter bank", "choice", "linear"),
    ("Filter bank normalization", "Filter bank normalization", "Normalization technique for filter bank", "choice", "bandwidth"),
    ("Mel style", "Mel style", "Mel style", "choice", "oshaughnessy"),
    ("Normalize window", "Normalize window", "Normalize analysis window", "toggle", "on"),
    ("Spectrum type", "Spectrum type", "Type of spectrum", "choice", "power"),
    ("Auto-determine FFT length", "Auto-determine FFT length", "Automatically determine FFT length", "toggle", "on"),
    ("FFT length", "FFT length", "Number of", "value", "DFT points 1024"),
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
    # Window：要填值或数据，取实例值或占位符
    _v = _get(values, "Window")
    if _v in (None, ''):
        parts.append("Analysis window = hamming(1024,'periodic')")
    else:
        parts.append("Analysis window = " + _one(_v))
    # Overlap length：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap length")
    if _v in (None, ''):
        parts.append("Number of overlapping samples between adjacent windows = 512")
    else:
        parts.append("Number of overlapping samples between adjacent windows = " + _one(_v))
    # Number of cepstral coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cepstral coefficients")
    if _v in (None, ''):
        parts.append("Number of cepstral coefficients in each feature vector = 13")
    else:
        parts.append("Number of cepstral coefficients in each feature vector = " + _one(_v))
    # Rectification：选择量，按文档取值分支
    _v = _get(values, "Rectification")
    if _v is None:
        parts.append("Type of nonlinear rectification = Logarithm")
    elif _same(_v, "Logarithm"):
        parts.append("Type of nonlinear rectification = Logarithm")
    elif _same(_v, "Cubic root"):
        parts.append("Type of nonlinear rectification = Cubic root")
    else:
        parts.append("Type of nonlinear rectification = " + _one(_v))
    # Append delta：开关量，if/else 分支
    _v = _get(values, "Append delta")
    if _v is None:
        parts.append("Append delta of MFCCs to feature vectors = on")
    elif _on(_v):
        parts.append("Append delta of MFCCs to feature vectors = on")
    else:
        parts.append("Append delta of MFCCs to feature vectors = off")
    # Append delta-delta：开关量，if/else 分支
    _v = _get(values, "Append delta-delta")
    if _v is None:
        parts.append("Append delta-delta of MFCCs to feature vectors = on")
    elif _on(_v):
        parts.append("Append delta-delta of MFCCs to feature vectors = on")
    else:
        parts.append("Append delta-delta of MFCCs to feature vectors = off")
    # Delta window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Delta window length")
    if _v in (None, ''):
        parts.append("Number of coefficients for calculating delta and delta-delta = 9")
    else:
        parts.append("Number of coefficients for calculating delta and delta-delta = " + _one(_v))
    # Number of feature vectors：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of feature vectors")
    if _v in (None, ''):
        parts.append("Number of = MFCC feature vectors in output 1")
    else:
        parts.append("Number of = " + _one(_v))
    # Number of overlapped feature vectors：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of overlapped feature vectors")
    if _v in (None, ''):
        parts.append("Number of feature vectors overlapped in output = 0")
    else:
        parts.append("Number of feature vectors overlapped in output = " + _one(_v))
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("Specify source of input sample rate = off")
    elif _on(_v):
        parts.append("Specify source of input sample rate = on")
    else:
        parts.append("Specify source of input sample rate = off")
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of input = 44.1e3")
    else:
        parts.append("Sample rate of input = " + _one(_v))
    # Number of bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bands")
    if _v in (None, ''):
        parts.append("Number of bands in mel filter bank = 32")
    else:
        parts.append("Number of bands in mel filter bank = " + _one(_v))
    # Auto-determine frequency range：开关量，if/else 分支
    _v = _get(values, "Auto-determine frequency range")
    if _v is None:
        parts.append("Automatically determine frequency range = on")
    elif _on(_v):
        parts.append("Automatically determine frequency range = on")
    else:
        parts.append("Automatically determine frequency range = off")
    # Frequency range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency range (Hz)")
    if _v in (None, ''):
        parts.append("Frequency range of mel filter bank = [0,22050]")
    else:
        parts.append("Frequency range of mel filter bank = " + _one(_v))
    # Filter bank design domain：选择量，按文档取值分支
    _v = _get(values, "Filter bank design domain")
    if _v is None:
        parts.append("Design domain of mel filter bank = linear")
    elif _same(_v, "linear"):
        parts.append("Design domain of mel filter bank = linear")
    elif _same(_v, "warped"):
        parts.append("Design domain of mel filter bank = warped")
    else:
        parts.append("Design domain of mel filter bank = " + _one(_v))
    # Filter bank normalization：选择量，按文档取值分支
    _v = _get(values, "Filter bank normalization")
    if _v is None:
        parts.append("Normalization technique for filter bank = bandwidth")
    elif _same(_v, "bandwidth"):
        parts.append("Normalization technique for filter bank = bandwidth")
    elif _same(_v, "area"):
        parts.append("Normalization technique for filter bank = area")
    elif _same(_v, "none"):
        parts.append("Normalization technique for filter bank = none")
    else:
        parts.append("Normalization technique for filter bank = " + _one(_v))
    # Mel style：选择量，按文档取值分支
    _v = _get(values, "Mel style")
    if _v is None:
        parts.append("Mel style = oshaughnessy")
    elif _same(_v, "oshaughnessy"):
        parts.append("Mel style = oshaughnessy")
    elif _same(_v, "slaney"):
        parts.append("Mel style = slaney")
    else:
        parts.append("Mel style = " + _one(_v))
    # Normalize window：开关量，if/else 分支
    _v = _get(values, "Normalize window")
    if _v is None:
        parts.append("Normalize analysis window = on")
    elif _on(_v):
        parts.append("Normalize analysis window = on")
    else:
        parts.append("Normalize analysis window = off")
    # Spectrum type：选择量，按文档取值分支
    _v = _get(values, "Spectrum type")
    if _v is None:
        parts.append("Type of spectrum = power")
    elif _same(_v, "power"):
        parts.append("Type of spectrum = power")
    elif _same(_v, "magnitude"):
        parts.append("Type of spectrum = magnitude")
    else:
        parts.append("Type of spectrum = " + _one(_v))
    # Auto-determine FFT length：开关量，if/else 分支
    _v = _get(values, "Auto-determine FFT length")
    if _v is None:
        parts.append("Automatically determine FFT length = on")
    elif _on(_v):
        parts.append("Automatically determine FFT length = on")
    else:
        parts.append("Automatically determine FFT length = off")
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("Number of = DFT points 1024")
    else:
        parts.append("Number of = " + _one(_v))

