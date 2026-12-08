# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Estimation/Power Spectrum Estimation/Cross_Spectrum_Estimator.md
"""块描述：Cross-Spectrum Estimator（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Cross-Spectrum Estimator"
TITLE = "Cross-Spectrum Estimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Power Spectrum Estimation/Cross_Spectrum_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate cross-power spectrum density"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Cross-Spectrum Estimator block estimates the cross-power spectrum density of two input signals, x and y, using Welch's method of averaged modified periodograms. The block buffers the input data into overlapping segments."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "First data input vector | matrix"),
    ("y", "input", "Second data input vector | matrix"),
    ("Output", "output", "Cross-power spectrum density vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Window length source", "Window length source", "Window length source", "choice", "Same as input frame length"),
    ("Window length", "Window length", "Length of window in samples", "value", "1024"),
    ("Window overlap (%)", "Window overlap (%)", "Percentage of overlap between windows", "value", "0"),
    ("Averaging method", "Averaging method", "Averaging method", "choice", "Running"),
    ("Specify forgetting factor from input port", "Specify forgetting factor from input port", "Specify forgetting factor from input port", "toggle", "off"),
    ("Forgetting factor", "Forgetting factor", "Exponential weighting forgetting factor", "value", "0.9"),
    ("Number of spectral averages", "Number of spectral averages", "Number of spectral averages", "value", "1"),
    ("FFT length source", "FFT length source", "Source of FFT length value", "choice", "Auto"),
    ("FFT length", "FFT length", "FFT length", "value", "128"),
    ("Window function", "Window function", "Window function", "choice", "Hann"),
    ("Sidelobe attenuation of window (dB)", "Sidelobe attenuation of window (dB)", "Sidelobe attenuation of window in dB", "value", "60"),
    ("Frequency range", "Frequency range", "Frequency range of the cross-spectrum estimate", "choice", "Centered"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "Inherit sample rate from input", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sample rate of input", "value", "44100"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
    # Window length source：选择量，按文档取值分支
    _v = _get(values, "Window length source")
    if _v is None:
        parts.append("Window length source = Same as input frame length")
    elif _same(_v, "Same as input frame length"):
        parts.append("Window length source = Same as input frame length")
    elif _same(_v, "Specify on dialog"):
        parts.append("Window length source = Specify on dialog")
    else:
        parts.append("Window length source = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("Length of window in samples = 1024")
    else:
        parts.append("Length of window in samples = " + _one(_v))
    # Window overlap (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window overlap (%)")
    if _v in (None, ''):
        parts.append("Percentage of overlap between windows = 0")
    else:
        parts.append("Percentage of overlap between windows = " + _one(_v))
    # Averaging method：选择量，按文档取值分支
    _v = _get(values, "Averaging method")
    if _v is None:
        parts.append("Averaging method = Running")
    elif _same(_v, "Running"):
        parts.append("Averaging method = Running")
    elif _same(_v, "Exponential"):
        parts.append("Averaging method = Exponential")
    else:
        parts.append("Averaging method = " + _one(_v))
    # Specify forgetting factor from input port：开关量，if/else 分支
    _v = _get(values, "Specify forgetting factor from input port")
    if _v is None:
        parts.append("Specify forgetting factor from input port = off")
    elif _on(_v):
        parts.append("Specify forgetting factor from input port = on")
    else:
        parts.append("Specify forgetting factor from input port = off")
    # Forgetting factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting factor")
    if _v in (None, ''):
        parts.append("Exponential weighting forgetting factor = 0.9")
    else:
        parts.append("Exponential weighting forgetting factor = " + _one(_v))
    # Number of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of spectral averages")
    if _v in (None, ''):
        parts.append("Number of spectral averages = 1")
    else:
        parts.append("Number of spectral averages = " + _one(_v))
    # FFT length source：选择量，按文档取值分支
    _v = _get(values, "FFT length source")
    if _v is None:
        parts.append("Source of FFT length value = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of FFT length value = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of FFT length value = Property")
    else:
        parts.append("Source of FFT length value = " + _one(_v))
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("FFT length = 128")
    else:
        parts.append("FFT length = " + _one(_v))
    # Window function：选择量，按文档取值分支
    _v = _get(values, "Window function")
    if _v is None:
        parts.append("Window function = Hann")
    elif _same(_v, "Hann"):
        parts.append("Window function = Hann")
    elif _same(_v, "Chebyshev"):
        parts.append("Window function = Chebyshev")
    elif _same(_v, "Flat Top"):
        parts.append("Window function = Flat Top")
    elif _same(_v, "Hamming"):
        parts.append("Window function = Hamming")
    elif _same(_v, "Kaiser"):
        parts.append("Window function = Kaiser")
    elif _same(_v, "Rectangular"):
        parts.append("Window function = Rectangular")
    else:
        parts.append("Window function = " + _one(_v))
    # Sidelobe attenuation of window (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sidelobe attenuation of window (dB)")
    if _v in (None, ''):
        parts.append("Sidelobe attenuation of window in dB = 60")
    else:
        parts.append("Sidelobe attenuation of window in dB = " + _one(_v))
    # Frequency range：选择量，按文档取值分支
    _v = _get(values, "Frequency range")
    if _v is None:
        parts.append("Frequency range of the cross-spectrum estimate = Centered")
    elif _same(_v, "Centered"):
        parts.append("Frequency range of the cross-spectrum estimate = Centered")
    elif _same(_v, "One-sided"):
        parts.append("Frequency range of the cross-spectrum estimate = One-sided")
    elif _same(_v, "Two-sided"):
        parts.append("Frequency range of the cross-spectrum estimate = Two-sided")
    else:
        parts.append("Frequency range of the cross-spectrum estimate = " + _one(_v))
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("Inherit sample rate from input = on")
    elif _on(_v):
        parts.append("Inherit sample rate from input = on")
    else:
        parts.append("Inherit sample rate from input = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of input = 44100")
    else:
        parts.append("Sample rate of input = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

