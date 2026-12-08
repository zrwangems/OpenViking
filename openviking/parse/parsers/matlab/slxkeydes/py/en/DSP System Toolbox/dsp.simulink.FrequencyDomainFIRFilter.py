# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Filter Implementations/Frequency_Domain_FIR_Filter.md
"""块描述：dsp.simulink.FrequencyDomainFIRFilter（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.FrequencyDomainFIRFilter"
TITLE = "Frequency-Domain FIR Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Implementations/Frequency_Domain_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Filter input signal in the frequency domain"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Frequency-Domain FIR Filter block implements frequency-domain, fast Fourier transform (FFT)-based filtering to filter a streaming input signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "Data Input vector | matrix"),
    ("Num", "input", "Time-domain FIR filter coefficients row vector | matrix (since R2024a)"),
    ("NumFFT", "input", "Frequency-domain FIR filter coefficients row vector | matrix | 3-D array (since R2024a)"),
    ("output", "unknown", "Filtered output vector | matrix | 3D array (since R2024a)"),
    ("latency", "unknown", "Filter latency positive integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Frequency-domain filter method", "Frequency-domain filter method", "Filtering method in frequency domain", "choice", "Overlap-save"),
    ("Numerator domain", "Numerator domain", "Numerator domain", "choice", "Time"),
    ("Specify coefficients from input port", "Specify coefficients from input port", "Flag to specify time-domain FIR filter coefficients", "toggle", "off"),
    ("Filter coefficients", "Filter coefficients", "Time-domain", "value", "FIR filter coefficients fir1(100,0.3)"),
    ("Specify frequency response from input port", "Specify frequency response from input port", "Flag to specify frequency-domain filter coefficients", "toggle", "off"),
    ("Frequency response", "Frequency response", "Frequency response of filter", "value", "fft(fir1(100,0.3),202)"),
    ("Number of propagation paths", "Number of propagation paths", "Number of propagation paths between each input channel and output channel pair", "value", "1"),
    ("Sum filtered output contributions from all input channels", "Sum filtered output contributions from all input channels", "Option to sum filtered output contributions from all input channels", "choice", "true"),
    ("Partition numerator to reduce latency", "Partition numerator to reduce latency", "Option to partition the numerator to reduce latency", "toggle", "off"),
    ("Numerator partition length", "Numerator partition length", "Partition length of numerator", "value", "32"),
    ("Time-domain numerator length", "Time-domain numerator length", "Time-domain numerator length", "value", "101"),
    ("Inherit FFT length from numerator length", "Inherit FFT length from numerator length", "Flag to inherit FFT length from the numerator length", "toggle", "on"),
    ("FFT length", "FFT length", "FFT length", "value", "1024"),
    ("Filter is real", "Filter is real", "Flag to specify if filter is real", "choice", "true"),
    ("Output filter latency", "Output filter latency", "Flag to output filter latency", "choice", "'off'"),
    ("View Filter Response", "View Filter Response", "Visualize frequency response button", "action", None),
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
    # Frequency-domain filter method：选择量，按文档取值分支
    _v = _get(values, "Frequency-domain filter method")
    if _v is None:
        parts.append("Filtering method in frequency domain = Overlap-save")
    elif _same(_v, "Overlap-save"):
        parts.append("Filtering method in frequency domain = Overlap-save")
    elif _same(_v, "Overlap-add"):
        parts.append("Filtering method in frequency domain = Overlap-add")
    else:
        parts.append("Filtering method in frequency domain = " + _one(_v))
    # Numerator domain：选择量，按文档取值分支
    _v = _get(values, "Numerator domain")
    if _v is None:
        parts.append("Numerator domain = Time")
    elif _same(_v, "Time"):
        parts.append("Numerator domain = Time")
    elif _same(_v, "Frequency"):
        parts.append("Numerator domain = Frequency")
    else:
        parts.append("Numerator domain = " + _one(_v))
    # Specify coefficients from input port：开关量，if/else 分支
    _v = _get(values, "Specify coefficients from input port")
    if _v is None:
        parts.append("Flag to specify time-domain FIR filter coefficients = off")
    elif _on(_v):
        parts.append("Flag to specify time-domain FIR filter coefficients = on")
    else:
        parts.append("Flag to specify time-domain FIR filter coefficients = off")
    # Filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficients")
    if _v in (None, ''):
        parts.append("Time-domain = FIR filter coefficients fir1(100,0.3)")
    else:
        parts.append("Time-domain = " + _one(_v))
    # Specify frequency response from input port：开关量，if/else 分支
    _v = _get(values, "Specify frequency response from input port")
    if _v is None:
        parts.append("Flag to specify frequency-domain filter coefficients = off")
    elif _on(_v):
        parts.append("Flag to specify frequency-domain filter coefficients = on")
    else:
        parts.append("Flag to specify frequency-domain filter coefficients = off")
    # Frequency response：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency response")
    if _v in (None, ''):
        parts.append("Frequency response of filter = fft(fir1(100,0.3),202)")
    else:
        parts.append("Frequency response of filter = " + _one(_v))
    # Number of propagation paths：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of propagation paths")
    if _v in (None, ''):
        parts.append("Number of propagation paths between each input channel and output channel pair = 1")
    else:
        parts.append("Number of propagation paths between each input channel and output channel pair = " + _one(_v))
    # Sum filtered output contributions from all input channels：选择量，按文档取值分支
    _v = _get(values, "Sum filtered output contributions from all input channels")
    if _v is None:
        parts.append("Option to sum filtered output contributions from all input channels = true")
    elif _same(_v, "true"):
        parts.append("Option to sum filtered output contributions from all input channels = true")
    elif _same(_v, "false"):
        parts.append("Option to sum filtered output contributions from all input channels = false")
    else:
        parts.append("Option to sum filtered output contributions from all input channels = " + _one(_v))
    # Partition numerator to reduce latency：开关量，if/else 分支
    _v = _get(values, "Partition numerator to reduce latency")
    if _v is None:
        parts.append("Option to partition the numerator to reduce latency = off")
    elif _on(_v):
        parts.append("Option to partition the numerator to reduce latency = on")
    else:
        parts.append("Option to partition the numerator to reduce latency = off")
    # Numerator partition length：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator partition length")
    if _v in (None, ''):
        parts.append("Partition length of numerator = 32")
    else:
        parts.append("Partition length of numerator = " + _one(_v))
    # Time-domain numerator length：要填值或数据，取实例值或占位符
    _v = _get(values, "Time-domain numerator length")
    if _v in (None, ''):
        parts.append("Time-domain numerator length = 101")
    else:
        parts.append("Time-domain numerator length = " + _one(_v))
    # Inherit FFT length from numerator length：开关量，if/else 分支
    _v = _get(values, "Inherit FFT length from numerator length")
    if _v is None:
        parts.append("Flag to inherit FFT length from the numerator length = on")
    elif _on(_v):
        parts.append("Flag to inherit FFT length from the numerator length = on")
    else:
        parts.append("Flag to inherit FFT length from the numerator length = off")
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("FFT length = 1024")
    else:
        parts.append("FFT length = " + _one(_v))
    # Filter is real：选择量，按文档取值分支
    _v = _get(values, "Filter is real")
    if _v is None:
        parts.append("Flag to specify if filter is real = true")
    elif _same(_v, "true"):
        parts.append("Flag to specify if filter is real = true")
    elif _same(_v, "false"):
        parts.append("Flag to specify if filter is real = false")
    else:
        parts.append("Flag to specify if filter is real = " + _one(_v))
    # Output filter latency：选择量，按文档取值分支
    _v = _get(values, "Output filter latency")
    if _v is None:
        parts.append("Flag to output filter latency = 'off'")
    elif _same(_v, "'off'"):
        parts.append("Flag to output filter latency = 'off'")
    elif _same(_v, "'on'"):
        parts.append("Flag to output filter latency = 'on'")
    else:
        parts.append("Flag to output filter latency = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("Visualize frequency response")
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

