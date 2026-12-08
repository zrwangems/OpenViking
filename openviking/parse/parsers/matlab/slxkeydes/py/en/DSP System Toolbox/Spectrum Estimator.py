# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Estimation/Power Spectrum Estimation/Spectrum_Estimator.md
"""块描述：Spectrum Estimator（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Spectrum Estimator"
TITLE = "Spectrum Estimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Power Spectrum Estimation/Spectrum_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate power spectrum or power-density spectrum"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Spectrum Estimator block outputs the power spectrum or power-density spectrum of a real or complex input signal, using the Welch method of averaged modified periodograms and the filter bank approach."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Input signal vector | matrix"),
    ("P", "output", "Power spectrum or power-density spectrum vector | matrix"),
    ("P_max", "output", "Max-hold spectrum vector | matrix"),
    ("P_min", "output", "Min-hold spectrum vector | matrix"),
    ("F", "output", "Output frequencies column vector"),
    ("RBW", "output", "Effective resolution bandwidth scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "Welch or filter bank", "choice", "Filter bank"),
    ("Number of taps per band", "Number of taps per band", "Number of filter taps per frequency band", "value", "12"),
    ("Spectrum type", "Spectrum type", "Type of spectrum", "choice", "Power"),
    ("Frequency resolution method", "Frequency resolution method", "Frequency resolution method", "choice", "Auto"),
    ("RBW (Hz)", "RBW (Hz)", "Resolution bandwidth", "value", "5"),
    ("Window length source", "Window length source", "Source of window length", "choice", "Same as input frame length"),
    ("Window length", "Window length", "Window length", "value", "1024"),
    ("Number of bands source", "Number of bands source", "Source of number of frequency bands", "choice", "Same as input frame size"),
    ("Number of bands", "Number of bands", "Number of frequency bands", "value", "1024"),
    ("FFT length source", "FFT length source", "Source of FFT length value", "choice", "Auto"),
    ("FFT length", "FFT length", "FFT length", "value", "1024"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "Inherit sample rate from input", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sample rate of input", "value", "44100"),
    ("Window function", "Window function", "Window function", "choice", "Hann"),
    ("Sidelobe attenuation of window (dB)", "Sidelobe attenuation of window (dB)", "Sidelobe attenuation of window", "value", "60"),
    ("Averaging method", "Averaging method", "Averaging method", "choice", "Exponential"),
    ("Number of spectral averages", "Number of spectral averages", "Number of spectral averages", "value", "1"),
    ("Specify forgetting factor from input port", "Specify forgetting factor from input port", "Specify forgetting factor from input port", "toggle", "off"),
    ("Forgetting factor", "Forgetting factor", "Forgetting factor", "value", "0.9"),
    ("Window overlap (%)", "Window overlap (%)", "Percentage of overlap between windows 0", "value", None),
    ("Reference load (ohms)", "Reference load (ohms)", "Reference load", "value", "1"),
    ("Frequency range", "Frequency range", "Frequency range of spectrum estimator", "choice", "Centered"),
    ("Power units", "Power units", "Power units", "choice", "dBm"),
    ("Output max-hold spectrum", "Output max-hold spectrum", "Output max-hold spectrum", "toggle", "off"),
    ("Output min-hold spectrum", "Output min-hold spectrum", "Output min-hold spectrum", "toggle", "off"),
    ("Output frequency vector", "Output frequency vector", "Output frequency vector", "toggle", "off"),
    ("Output effective RBW", "Output effective RBW", "Output effective RBW", "toggle", "off"),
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
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("Welch or filter bank = Filter bank")
    elif _same(_v, "Filter bank"):
        parts.append("Welch or filter bank = Filter bank")
    elif _same(_v, "Welch"):
        parts.append("Welch or filter bank = Welch")
    else:
        parts.append("Welch or filter bank = " + _one(_v))
    # Number of taps per band：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of taps per band")
    if _v in (None, ''):
        parts.append("Number of filter taps per frequency band = 12")
    else:
        parts.append("Number of filter taps per frequency band = " + _one(_v))
    # Spectrum type：选择量，按文档取值分支
    _v = _get(values, "Spectrum type")
    if _v is None:
        parts.append("Type of spectrum = Power")
    elif _same(_v, "Power"):
        parts.append("Type of spectrum = Power")
    elif _same(_v, "Power density"):
        parts.append("Type of spectrum = Power density")
    else:
        parts.append("Type of spectrum = " + _one(_v))
    # Frequency resolution method：选择量，按文档取值分支
    _v = _get(values, "Frequency resolution method")
    if _v is None:
        parts.append("Frequency resolution method = Auto")
    elif _same(_v, "Auto"):
        parts.append("Frequency resolution method = Auto")
    elif _same(_v, "RBW"):
        parts.append("Frequency resolution method = RBW")
    elif _same(_v, "Number of frequency bands"):
        parts.append("Frequency resolution method = Number of frequency bands")
    else:
        parts.append("Frequency resolution method = " + _one(_v))
    # RBW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "RBW (Hz)")
    if _v in (None, ''):
        parts.append("Resolution bandwidth = 5")
    else:
        parts.append("Resolution bandwidth = " + _one(_v))
    # Window length source：选择量，按文档取值分支
    _v = _get(values, "Window length source")
    if _v is None:
        parts.append("Source of window length = Same as input frame length")
    elif _same(_v, "Same as input frame length"):
        parts.append("Source of window length = Same as input frame length")
    elif _same(_v, "Specify on dialog"):
        parts.append("Source of window length = Specify on dialog")
    else:
        parts.append("Source of window length = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("Window length = 1024")
    else:
        parts.append("Window length = " + _one(_v))
    # Number of bands source：选择量，按文档取值分支
    _v = _get(values, "Number of bands source")
    if _v is None:
        parts.append("Source of number of frequency bands = Same as input frame size")
    elif _same(_v, "Same as input frame size"):
        parts.append("Source of number of frequency bands = Same as input frame size")
    elif _same(_v, "Specify on dialog"):
        parts.append("Source of number of frequency bands = Specify on dialog")
    else:
        parts.append("Source of number of frequency bands = " + _one(_v))
    # Number of bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bands")
    if _v in (None, ''):
        parts.append("Number of frequency bands = 1024")
    else:
        parts.append("Number of frequency bands = " + _one(_v))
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
        parts.append("FFT length = 1024")
    else:
        parts.append("FFT length = " + _one(_v))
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
        parts.append("Sidelobe attenuation of window = 60")
    else:
        parts.append("Sidelobe attenuation of window = " + _one(_v))
    # Averaging method：选择量，按文档取值分支
    _v = _get(values, "Averaging method")
    if _v is None:
        parts.append("Averaging method = Exponential")
    elif _same(_v, "Exponential"):
        parts.append("Averaging method = Exponential")
    elif _same(_v, "Running"):
        parts.append("Averaging method = Running")
    else:
        parts.append("Averaging method = " + _one(_v))
    # Number of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of spectral averages")
    if _v in (None, ''):
        parts.append("Number of spectral averages = 1")
    else:
        parts.append("Number of spectral averages = " + _one(_v))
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
        parts.append("Forgetting factor = 0.9")
    else:
        parts.append("Forgetting factor = " + _one(_v))
    # Window overlap (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window overlap (%)")
    if _v not in (None, ''):
        parts.append("Percentage of overlap between windows 0 = " + _one(_v))
    # Reference load (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference load (ohms)")
    if _v in (None, ''):
        parts.append("Reference load = 1")
    else:
        parts.append("Reference load = " + _one(_v))
    # Frequency range：选择量，按文档取值分支
    _v = _get(values, "Frequency range")
    if _v is None:
        parts.append("Frequency range of spectrum estimator = Centered")
    elif _same(_v, "Centered"):
        parts.append("Frequency range of spectrum estimator = Centered")
    elif _same(_v, "One-sided"):
        parts.append("Frequency range of spectrum estimator = One-sided")
    elif _same(_v, "Two-sided"):
        parts.append("Frequency range of spectrum estimator = Two-sided")
    else:
        parts.append("Frequency range of spectrum estimator = " + _one(_v))
    # Power units：选择量，按文档取值分支
    _v = _get(values, "Power units")
    if _v is None:
        parts.append("Power units = dBm")
    elif _same(_v, "dBm"):
        parts.append("Power units = dBm")
    elif _same(_v, "Watts"):
        parts.append("Power units = Watts")
    elif _same(_v, "dBW"):
        parts.append("Power units = dBW")
    else:
        parts.append("Power units = " + _one(_v))
    # Output max-hold spectrum：开关量，if/else 分支
    _v = _get(values, "Output max-hold spectrum")
    if _v is None:
        parts.append("Output max-hold spectrum = off")
    elif _on(_v):
        parts.append("Output max-hold spectrum = on")
    else:
        parts.append("Output max-hold spectrum = off")
    # Output min-hold spectrum：开关量，if/else 分支
    _v = _get(values, "Output min-hold spectrum")
    if _v is None:
        parts.append("Output min-hold spectrum = off")
    elif _on(_v):
        parts.append("Output min-hold spectrum = on")
    else:
        parts.append("Output min-hold spectrum = off")
    # Output frequency vector：开关量，if/else 分支
    _v = _get(values, "Output frequency vector")
    if _v is None:
        parts.append("Output frequency vector = off")
    elif _on(_v):
        parts.append("Output frequency vector = on")
    else:
        parts.append("Output frequency vector = off")
    # Output effective RBW：开关量，if/else 分支
    _v = _get(values, "Output effective RBW")
    if _v is None:
        parts.append("Output effective RBW = off")
    elif _on(_v):
        parts.append("Output effective RBW = on")
    else:
        parts.append("Output effective RBW = off")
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

