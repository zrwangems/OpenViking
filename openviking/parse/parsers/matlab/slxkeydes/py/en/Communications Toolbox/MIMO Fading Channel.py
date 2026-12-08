# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Channels/MIMO_Fading_Channel.md
"""块描述：MIMO Fading Channel（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MIMO Fading Channel"
TITLE = "MIMO Fading Channel"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Channels/MIMO_Fading_Channel.md",
    "Communications Toolbox/MIMO/MIMO_Fading_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Filter input signal through MIMO multipath fading channel"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The MIMO Fading Channel block filters an input signal using a multi-input/multi-output (MIMO) multipath fading channel."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("in", "input", "Input data signal vector"),
    ("Tx Sel", "input", "Select active transmit antennas binary vector"),
    ("Rx Sel", "input", "Select active receive antennas binary vector"),
    ("Init Time", "input", "Initial time offset nonnegative scalar"),
    ("Out", "output", "Output data signal for fading channel vector"),
    ("Gain", "output", "Discrete path gains 4-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Inherit sample rate from input", "Inherit sample rate from input", "Option to inherit the sample rate from input", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Input signal sample rate", "value", "1"),
    ("Discrete path delays (s)", "Discrete path delays (s)", "Delays for each discrete path", "value", "0"),
    ("Average path gains (dB)", "Average path gains (dB)", "Average gain for each discrete path", "value", "0"),
    ("Normalize average path gains to 0 dB", "Normalize average path gains to 0 dB", "Option to normalize average path gains to 0 dB", "toggle", "on"),
    ("Fading distribution", "Fading distribution", "Fading distribution of channel", "choice", "Rayleigh"),
    ("K-factors", "K-factors", "K-factor of", "value", "Rician fading channel 3"),
    ("LOS path Doppler shifts (Hz)", "LOS path Doppler shifts (Hz)", "Doppler shifts for line-of-sight components", "value", "0"),
    ("LOS path initial phases (rad)", "LOS path initial phases (rad)", "Initial phases for line-of-sight components", "value", "0"),
    ("Maximum Doppler shift (Hz)", "Maximum Doppler shift (Hz)", "Maximum", "value", "Doppler shift for all channel paths 0.001"),
    ("Doppler spectrum", "Doppler spectrum", "Doppler spectrum shape for all channel paths", "value", "doppler('Jakes')"),
    ("Specify spatial correlation", "Specify spatial correlation", "Spatial correlation mode", "choice", "None"),
    ("Number of transmit antennas", "Number of transmit antennas", "Number of transmit antennas", "value", "2"),
    ("Number of receive antennas", "Number of receive antennas", "Number of receive antennas", "value", "2"),
    ("Transmit spatial correlation", "Transmit spatial correlation", "Spatial correlation of transmitter", "value", "[1 0; 0 1]"),
    ("Receive spatial correlation", "Receive spatial correlation", "Spatial correlation of receiver", "value", "[1 0; 0 1]"),
    ("Combined spatial correlation", "Combined spatial correlation", "Combined spatial correlation matrix", "value", "[1 0 0 0; 0 1 0 0; 0 0 1 0; 0 0 0 1]"),
    ("Normalize outputs by number of receive antennas", "Normalize outputs by number of receive antennas", "Normalize channel output", "toggle", "on"),
    ("Simulate using", "Simulate using", "Compilation type", "choice", "Interpreted execution"),
    ("Antenna selection scheme", "Antenna selection scheme", "Antenna selection scheme", "choice", "Off"),
    ("Technique for generating fading samples", "Technique for generating fading samples", "Channel modeling technique Filtered", "choice", "Gaussian noise"),
    ("Number of sinusoids", "Number of sinusoids", "Number of sinusoids used", "value", "48"),
    ("Initial time source", "Initial time source", "Source of initial time offset", "choice", "Property"),
    ("Initial time (s)", "Initial time (s)", "Initial time offset", "value", "0"),
    ("Initial seed", "Initial seed", "Random number generator initial seed", "value", "73"),
    ("Output channel path gains", "Output channel path gains", "Option to output channel path gains", "toggle", "off"),
    ("Channel visualization", "Channel visualization", "Select the channel visualization", "choice", "Off"),
    ("Antenna pair to display", "Antenna pair to display", "Transmit-receive antenna pair to display", "value", "[1,1]"),
    ("Percentage of samples to display", "Percentage of samples to display", "Percentage of samples to display", "choice", "25%"),
    ("Path for Doppler spectrum display", "Path for Doppler spectrum display", "Path for which", "value", "Doppler spectrum is displayed 1"),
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
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("Option to inherit the sample rate from input = on")
    elif _on(_v):
        parts.append("Option to inherit the sample rate from input = on")
    else:
        parts.append("Option to inherit the sample rate from input = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Input signal sample rate = 1")
    else:
        parts.append("Input signal sample rate = " + _one(_v))
    # Discrete path delays (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete path delays (s)")
    if _v in (None, ''):
        parts.append("Delays for each discrete path = 0")
    else:
        parts.append("Delays for each discrete path = " + _one(_v))
    # Average path gains (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Average path gains (dB)")
    if _v in (None, ''):
        parts.append("Average gain for each discrete path = 0")
    else:
        parts.append("Average gain for each discrete path = " + _one(_v))
    # Normalize average path gains to 0 dB：开关量，if/else 分支
    _v = _get(values, "Normalize average path gains to 0 dB")
    if _v is None:
        parts.append("Option to normalize average path gains to 0 dB = on")
    elif _on(_v):
        parts.append("Option to normalize average path gains to 0 dB = on")
    else:
        parts.append("Option to normalize average path gains to 0 dB = off")
    # Fading distribution：选择量，按文档取值分支
    _v = _get(values, "Fading distribution")
    if _v is None:
        parts.append("Fading distribution of channel = Rayleigh")
    elif _same(_v, "Rayleigh"):
        parts.append("Fading distribution of channel = Rayleigh")
    elif _same(_v, "Rician"):
        parts.append("Fading distribution of channel = Rician")
    else:
        parts.append("Fading distribution of channel = " + _one(_v))
    # K-factors：要填值或数据，取实例值或占位符
    _v = _get(values, "K-factors")
    if _v in (None, ''):
        parts.append("K-factor of = Rician fading channel 3")
    else:
        parts.append("K-factor of = " + _one(_v))
    # LOS path Doppler shifts (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "LOS path Doppler shifts (Hz)")
    if _v in (None, ''):
        parts.append("Doppler shifts for line-of-sight components = 0")
    else:
        parts.append("Doppler shifts for line-of-sight components = " + _one(_v))
    # LOS path initial phases (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "LOS path initial phases (rad)")
    if _v in (None, ''):
        parts.append("Initial phases for line-of-sight components = 0")
    else:
        parts.append("Initial phases for line-of-sight components = " + _one(_v))
    # Maximum Doppler shift (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Doppler shift (Hz)")
    if _v in (None, ''):
        parts.append("Maximum = Doppler shift for all channel paths 0.001")
    else:
        parts.append("Maximum = " + _one(_v))
    # Doppler spectrum：要填值或数据，取实例值或占位符
    _v = _get(values, "Doppler spectrum")
    if _v in (None, ''):
        parts.append("Doppler spectrum shape for all channel paths = doppler('Jakes')")
    else:
        parts.append("Doppler spectrum shape for all channel paths = " + _one(_v))
    # Specify spatial correlation：选择量，按文档取值分支
    _v = _get(values, "Specify spatial correlation")
    if _v is None:
        parts.append("Spatial correlation mode = None")
    elif _same(_v, "None"):
        parts.append("Spatial correlation mode = None")
    elif _same(_v, "Separate Tx Rx"):
        parts.append("Spatial correlation mode = Separate Tx Rx")
    elif _same(_v, "Combined"):
        parts.append("Spatial correlation mode = Combined")
    else:
        parts.append("Spatial correlation mode = " + _one(_v))
    # Number of transmit antennas：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of transmit antennas")
    if _v in (None, ''):
        parts.append("Number of transmit antennas = 2")
    else:
        parts.append("Number of transmit antennas = " + _one(_v))
    # Number of receive antennas：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of receive antennas")
    if _v in (None, ''):
        parts.append("Number of receive antennas = 2")
    else:
        parts.append("Number of receive antennas = " + _one(_v))
    # Transmit spatial correlation：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmit spatial correlation")
    if _v in (None, ''):
        parts.append("Spatial correlation of transmitter = [1 0; 0 1]")
    else:
        parts.append("Spatial correlation of transmitter = " + _one(_v))
    # Receive spatial correlation：要填值或数据，取实例值或占位符
    _v = _get(values, "Receive spatial correlation")
    if _v in (None, ''):
        parts.append("Spatial correlation of receiver = [1 0; 0 1]")
    else:
        parts.append("Spatial correlation of receiver = " + _one(_v))
    # Combined spatial correlation：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined spatial correlation")
    if _v in (None, ''):
        parts.append("Combined spatial correlation matrix = [1 0 0 0; 0 1 0 0; 0 0 1 0; 0 0 0 1]")
    else:
        parts.append("Combined spatial correlation matrix = " + _one(_v))
    # Normalize outputs by number of receive antennas：开关量，if/else 分支
    _v = _get(values, "Normalize outputs by number of receive antennas")
    if _v is None:
        parts.append("Normalize channel output = on")
    elif _on(_v):
        parts.append("Normalize channel output = on")
    else:
        parts.append("Normalize channel output = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Compilation type = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Compilation type = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Compilation type = Code generation")
    else:
        parts.append("Compilation type = " + _one(_v))
    # Antenna selection scheme：选择量，按文档取值分支
    _v = _get(values, "Antenna selection scheme")
    if _v is None:
        parts.append("Antenna selection scheme = Off")
    elif _same(_v, "Off"):
        parts.append("Antenna selection scheme = Off")
    elif _same(_v, "Tx"):
        parts.append("Antenna selection scheme = Tx")
    elif _same(_v, "Rx"):
        parts.append("Antenna selection scheme = Rx")
    elif _same(_v, "Tx and Rx"):
        parts.append("Antenna selection scheme = Tx and Rx")
    else:
        parts.append("Antenna selection scheme = " + _one(_v))
    # Technique for generating fading samples：选择量，按文档取值分支
    _v = _get(values, "Technique for generating fading samples")
    if _v is None:
        parts.append("Channel modeling technique Filtered = Gaussian noise")
    elif _same(_v, "Gaussian noise"):
        parts.append("Channel modeling technique Filtered = Gaussian noise")
    elif _same(_v, "Sum of sinusoids"):
        parts.append("Channel modeling technique Filtered = Sum of sinusoids")
    else:
        parts.append("Channel modeling technique Filtered = " + _one(_v))
    # Number of sinusoids：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sinusoids")
    if _v in (None, ''):
        parts.append("Number of sinusoids used = 48")
    else:
        parts.append("Number of sinusoids used = " + _one(_v))
    # Initial time source：选择量，按文档取值分支
    _v = _get(values, "Initial time source")
    if _v is None:
        parts.append("Source of initial time offset = Property")
    elif _same(_v, "Property"):
        parts.append("Source of initial time offset = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of initial time offset = Input port")
    else:
        parts.append("Source of initial time offset = " + _one(_v))
    # Initial time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial time (s)")
    if _v in (None, ''):
        parts.append("Initial time offset = 0")
    else:
        parts.append("Initial time offset = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("Random number generator initial seed = 73")
    else:
        parts.append("Random number generator initial seed = " + _one(_v))
    # Output channel path gains：开关量，if/else 分支
    _v = _get(values, "Output channel path gains")
    if _v is None:
        parts.append("Option to output channel path gains = off")
    elif _on(_v):
        parts.append("Option to output channel path gains = on")
    else:
        parts.append("Option to output channel path gains = off")
    # Channel visualization：选择量，按文档取值分支
    _v = _get(values, "Channel visualization")
    if _v is None:
        parts.append("Select the channel visualization = Off")
    elif _same(_v, "Off"):
        parts.append("Select the channel visualization = Off")
    elif _same(_v, "Impulse response"):
        parts.append("Select the channel visualization = Impulse response")
    elif _same(_v, "Frequency response"):
        parts.append("Select the channel visualization = Frequency response")
    elif _same(_v, "Doppler spectrum"):
        parts.append("Select the channel visualization = Doppler spectrum")
    elif _same(_v, "Impulse and frequency responses"):
        parts.append("Select the channel visualization = Impulse and frequency responses")
    else:
        parts.append("Select the channel visualization = " + _one(_v))
    # Antenna pair to display：要填值或数据，取实例值或占位符
    _v = _get(values, "Antenna pair to display")
    if _v in (None, ''):
        parts.append("Transmit-receive antenna pair to display = [1,1]")
    else:
        parts.append("Transmit-receive antenna pair to display = " + _one(_v))
    # Percentage of samples to display：选择量，按文档取值分支
    _v = _get(values, "Percentage of samples to display")
    if _v is None:
        parts.append("Percentage of samples to display = 25%")
    elif _same(_v, "25%"):
        parts.append("Percentage of samples to display = 25%")
    elif _same(_v, "10%"):
        parts.append("Percentage of samples to display = 10%")
    elif _same(_v, "50%"):
        parts.append("Percentage of samples to display = 50%")
    elif _same(_v, "100%"):
        parts.append("Percentage of samples to display = 100%")
    else:
        parts.append("Percentage of samples to display = " + _one(_v))
    # Path for Doppler spectrum display：要填值或数据，取实例值或占位符
    _v = _get(values, "Path for Doppler spectrum display")
    if _v in (None, ''):
        parts.append("Path for which = Doppler spectrum is displayed 1")
    else:
        parts.append("Path for which = " + _one(_v))

