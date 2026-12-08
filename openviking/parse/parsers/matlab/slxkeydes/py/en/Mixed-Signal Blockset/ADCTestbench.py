# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/ADC/Measurements & Testbenches/ADC_Testbench.md
"""块描述：ADCTestbench（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ADCTestbench"
TITLE = "ADC Testbench"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/ADC/Measurements & Testbenches/ADC_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measures DC and AC performance metrics of ADC output"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The ADC Testbench block measures both DC and AC performance metrics. DC performance metrics include offset error and gain error."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("from adc digital", "input", "Digital signal from ADC output scalar"),
    ("from adc ready", "input", "Conversion ready signal from ADC output scalar"),
    ("to adc analog", "output", "Analog stimulus signal for ADC input scalar"),
    ("to adc start", "output", "External start conversion clock for ADC scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Measurement", "Measurement", "Select whether to measure DC or AC performance metrics", "choice", "DC"),
    ("Recommended min. simulation stop time (s)", "Recommended min. simulation stop time (s)", "Minimum time simulation must run for meaningful result", "value", "2.048e-02"),
    ("Set as model stop time", "Set as model stop time", "Automatically set recommended min. simulation stop time as model stop time button", "action", None),
    ("Endpoint", "Endpoint", "Measure DNL, INL using endpoint method", "toggle", "on"),
    ("Best fit", "Best fit", "Measure DNL, INL using best fit method", "toggle", "on"),
    ("Plot DC analysis result", "Plot DC analysis result", "Plot DC analysis results button", "action", None),
    ("Export measurement result", "Export measurement result", "Store detailed test results to base workspace button", "action", None),
    ("Sample interval (s)", "Sample interval (s)", "Rate at which ADC", "value", "Testbench polls input 1e-6"),
    ("Distortion measurement type", "Distortion measurement type", "Type of distortion to measure", "choice", "Harmonic"),
    ("Analog stimulus frequency (Hz)", "Analog stimulus frequency (Hz)", "Frequency of the analog input signal to", "value", None),
    ("Resolution bandwidth (Hz)", "Resolution bandwidth (Hz)", "Resolution bandwidth positive real scalar", "value", None),
    ("Start conversion frequency (Hz)", "Start conversion frequency (Hz)", "Frequency of the start conversion clock of the", "value", "ADC 1e6"),
    ("RMS aperture jitter (s)", "RMS aperture jitter (s)", "RMS aperture jitter to be added by the start conversion clock", "value", "40e-12"),
    ("Error tolerance (LSB)", "Error tolerance (LSB)", "Maximum difference between successive samples of analog signal", "value", "0.1"),
    ("Automatically determine sweep range", "Automatically determine sweep range", "Automatically determine sweep range", "toggle", "on"),
    ("Sweep range", "Sweep range", "Custom sweep range", "value", "[-1 1]"),
    ("Stop simulation on completion", "Stop simulation on completion", "Stop simulation on completion", "toggle", "on"),
    ("Autofill setup parameter", "Autofill setup parameter", "Automatically propagate setup parameters from ADC button", "action", None),
    ("Number of bits", "Number of bits", "Number of physical output bits", "value", "10"),
    ("Input range (V)", "Input range (V)", "ADC dynamic range", "value", "[-1 1]"),
    ("Hold off time (s)", "Hold off time (s)", "Delay before measurement analysis", "value", "0"),
    ("Show spectrum analyzer during simulation", "Show spectrum analyzer during simulation", "Displays spectrum analyzer during simulation", "toggle", "off"),
    ("Enable increased buffer size", "Enable increased buffer size", "Enable increased buffer size", "toggle", "off"),
    ("Buffer size", "Buffer size", "Number of samples of the input buffering available during simulation", "value", "5"),
    ("Autofill target metric", "Autofill target metric", "Automatically propagate target metrics from ADC button", "action", None),
    ("Offset error", "Offset error", "Shifts quantization steps by specific value 1.5", "value", "LSB"),
    ("Gain error", "Gain error", "Error on the slope of ADC transfer curve 1", "value", "LSB"),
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
    # Measurement：选择量，按文档取值分支
    _v = _get(values, "Measurement")
    if _v is None:
        parts.append("Select whether to measure DC or AC performance metrics = DC")
    elif _same(_v, "DC"):
        parts.append("Select whether to measure DC or AC performance metrics = DC")
    elif _same(_v, "AC"):
        parts.append("Select whether to measure DC or AC performance metrics = AC")
    else:
        parts.append("Select whether to measure DC or AC performance metrics = " + _one(_v))
    # Recommended min. simulation stop time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Recommended min. simulation stop time (s)")
    if _v in (None, ''):
        parts.append("Minimum time simulation must run for meaningful result = 2.048e-02")
    else:
        parts.append("Minimum time simulation must run for meaningful result = " + _one(_v))
    # Set as model stop time：按钮型，只有帮助说明
    parts.append("Automatically set recommended min. simulation stop time as model stop time")
    # Endpoint：开关量，if/else 分支
    _v = _get(values, "Endpoint")
    if _v is None:
        parts.append("Measure DNL, INL using endpoint method = on")
    elif _on(_v):
        parts.append("Measure DNL, INL using endpoint method = on")
    else:
        parts.append("Measure DNL, INL using endpoint method = off")
    # Best fit：开关量，if/else 分支
    _v = _get(values, "Best fit")
    if _v is None:
        parts.append("Measure DNL, INL using best fit method = on")
    elif _on(_v):
        parts.append("Measure DNL, INL using best fit method = on")
    else:
        parts.append("Measure DNL, INL using best fit method = off")
    # Plot DC analysis result：按钮型，只有帮助说明
    parts.append("Plot DC analysis results")
    # Export measurement result：按钮型，只有帮助说明
    parts.append("Store detailed test results to base workspace")
    # Sample interval (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample interval (s)")
    if _v in (None, ''):
        parts.append("Rate at which ADC = Testbench polls input 1e-6")
    else:
        parts.append("Rate at which ADC = " + _one(_v))
    # Distortion measurement type：选择量，按文档取值分支
    _v = _get(values, "Distortion measurement type")
    if _v is None:
        parts.append("Type of distortion to measure = Harmonic")
    elif _same(_v, "Harmonic"):
        parts.append("Type of distortion to measure = Harmonic")
    elif _same(_v, "Intermodulation"):
        parts.append("Type of distortion to measure = Intermodulation")
    else:
        parts.append("Type of distortion to measure = " + _one(_v))
    # Analog stimulus frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Analog stimulus frequency (Hz)")
    if _v not in (None, ''):
        parts.append("Frequency of the analog input signal to = " + _one(_v))
    # Resolution bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution bandwidth (Hz)")
    if _v not in (None, ''):
        parts.append("Resolution bandwidth positive real scalar = " + _one(_v))
    # Start conversion frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start conversion frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency of the start conversion clock of the = ADC 1e6")
    else:
        parts.append("Frequency of the start conversion clock of the = " + _one(_v))
    # RMS aperture jitter (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "RMS aperture jitter (s)")
    if _v in (None, ''):
        parts.append("RMS aperture jitter to be added by the start conversion clock = 40e-12")
    else:
        parts.append("RMS aperture jitter to be added by the start conversion clock = " + _one(_v))
    # Error tolerance (LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error tolerance (LSB)")
    if _v in (None, ''):
        parts.append("Maximum difference between successive samples of analog signal = 0.1")
    else:
        parts.append("Maximum difference between successive samples of analog signal = " + _one(_v))
    # Automatically determine sweep range：开关量，if/else 分支
    _v = _get(values, "Automatically determine sweep range")
    if _v is None:
        parts.append("Automatically determine sweep range = on")
    elif _on(_v):
        parts.append("Automatically determine sweep range = on")
    else:
        parts.append("Automatically determine sweep range = off")
    # Sweep range：要填值或数据，取实例值或占位符
    _v = _get(values, "Sweep range")
    if _v in (None, ''):
        parts.append("Custom sweep range = [-1 1]")
    else:
        parts.append("Custom sweep range = " + _one(_v))
    # Stop simulation on completion：开关量，if/else 分支
    _v = _get(values, "Stop simulation on completion")
    if _v is None:
        parts.append("Stop simulation on completion = on")
    elif _on(_v):
        parts.append("Stop simulation on completion = on")
    else:
        parts.append("Stop simulation on completion = off")
    # Autofill setup parameter：按钮型，只有帮助说明
    parts.append("Automatically propagate setup parameters from ADC")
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
    # Hold off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time (s)")
    if _v in (None, ''):
        parts.append("Delay before measurement analysis = 0")
    else:
        parts.append("Delay before measurement analysis = " + _one(_v))
    # Show spectrum analyzer during simulation：开关量，if/else 分支
    _v = _get(values, "Show spectrum analyzer during simulation")
    if _v is None:
        parts.append("Displays spectrum analyzer during simulation = off")
    elif _on(_v):
        parts.append("Displays spectrum analyzer during simulation = on")
    else:
        parts.append("Displays spectrum analyzer during simulation = off")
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
        parts.append("Number of samples of the input buffering available during simulation = 5")
    else:
        parts.append("Number of samples of the input buffering available during simulation = " + _one(_v))
    # Autofill target metric：按钮型，只有帮助说明
    parts.append("Automatically propagate target metrics from ADC")
    # Offset error：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset error")
    if _v in (None, ''):
        parts.append("Shifts quantization steps by specific value 1.5 = LSB")
    else:
        parts.append("Shifts quantization steps by specific value 1.5 = " + _one(_v))
    # Gain error：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain error")
    if _v in (None, ''):
        parts.append("Error on the slope of ADC transfer curve 1 = LSB")
    else:
        parts.append("Error on the slope of ADC transfer curve 1 = " + _one(_v))

