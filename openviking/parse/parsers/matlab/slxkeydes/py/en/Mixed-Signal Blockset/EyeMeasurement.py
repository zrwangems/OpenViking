# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/Utilities/Eye_Measurement.md
"""块描述：EyeMeasurement（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EyeMeasurement"
TITLE = "Eye Measurement"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Eye_Measurement.md",
    "SerDes Toolbox/Utilities/Eye_Measurement.md",
    "Signal Integrity Toolbox/Utilities/Eye_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Calculate metrics from eye diagram"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Eye Measurement block generates eye pattern from time-domain waveform data and calculates metrics from the generated pattern."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "Input data scalar"),
    ("clock", "input", "Sampling clock for input data scalar"),
    ("thresholds", "input", "Symbol thresholds used to separate symbols vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable threshold input port", "Enable threshold input port", "Enable threshold input port", "toggle", "on"),
    ("Modulation", "Modulation", "Number of symbol levels in eye diagram", "value", "2"),
    ("Symbol thresholds", "Symbol thresholds", "Symbol thresholds", "value", "auto"),
    ("Enable clock input port", "Enable clock input port", "Enable clock input port", "toggle", "on"),
    ("Clock type", "Clock type", "Determine how to sample waveform clock signal", "choice", "Rising"),
    ("Clock threshold", "Clock threshold", "Edge detection threshold for waveform clocks", "value", "0"),
    ("Clock mode", "Clock mode", "Represent how data is captured by recovered clock", "choice", "Clocked"),
    ("Clock phase offset", "Clock phase offset", "Phase delay for moving clock", "value", "PDF 0"),
    ("Window phase offset", "Window phase offset", "Delay between ideal clock edge and timing origin", "value", "0"),
    ("Symbols per diagram", "Symbols per diagram", "Width of eye diagram in symbols", "value", "2"),
    ("Amplitude range", "Amplitude range", "Minimum and maximum eye amplitudes in eye diagram", "value", "[]"),
    ("Amplitude bins", "Amplitude bins", "Number of amplitude bins in eye diagram", "value", "257"),
    ("Time bins", "Time bins", "Number of time bins in eye diagram", "value", "256"),
    ("Hold off time", "Hold off time", "Delay before measurement analysis", "value", "0"),
    ("Symbol time", "Symbol time", "Time for one symbol", "value", "16e-9"),
    ("Sample time", "Sample time", "Time for one sample", "value", "[1e-9, 0]"),
    ("Add Metric", "Add Metric", "Add new metric to calculate button", "action", None),
    ("Remove Selected Metrics", "Remove Selected Metrics", "Remove selected metrics button", "action", None),
    ("Store results in base workspace", "Store results in base workspace", "Store metric results to base workspace", "toggle", "off"),
    ("Metrics variable name", "Metrics variable name", "Name of metrics variable that stores measurement results", "choice", "ans"),
    ("Export to file", "Export to file", "Export simulation results to file button", "action", None),
    ("Export to base workspace", "Export to base workspace", "Export simulation results to base workspace button", "action", None),
    ("Eye mask type", "Eye mask type", "Shape of eye mask", "choice", "Off"),
    ("W1 (UI)", "W1 (UI)", "Width of rectangle, diamond, and center of hexagon eye masks", "value", "0.2"),
    ("W2 (UI)", "W2 (UI)", "Width of top and bottom of hexagon eye mask", "value", "0.1"),
    ("H", "H", "Height of rectangle, diamond, or hexagon eye masks", "value", "0.1"),
    ("Position mask in eye", "Position mask in eye", "Position of origin of shape of mask in eye diagram", "choice", "At clock"),
    ("Custom eye mask", "Custom eye mask", "Define custom eye mask from eye mask object", "value", "[]"),
    ("Margin SER", "Margin SER", "Symbol error rate to measure eye mask margin", "value", "1e-5"),
    ("Margin extrapolation", "Margin extrapolation", "Extrapolation method to generate eye contours", "value", "none"),
    ("Mask variable name", "Mask variable name", "Name of mask variable to export mask", "choice", "ans"),
    ("Export mask to file", "Export mask to file", "Export mask to file button", "action", None),
    ("Export mask to base workspace", "Export mask to base workspace", "Export mask to base workspace button", "action", None),
    ("Show plots at end of simulation", "Show plots at end of simulation", "Automatically show plots at end of simulation", "toggle", "on"),
    ("Plot grouping", "Plot grouping", "define how plots are grouped together", "choice", "Subplot on same figure"),
    ("Add Plot", "Add Plot", "Add new plot to show button", "action", None),
    ("Remove Selected Plots", "Remove Selected Plots", "Remove selected plots button", "action", None),
    ("Show Plots", "Show Plots", "Show plots button", "action", None),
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
    # Enable threshold input port：开关量，if/else 分支
    _v = _get(values, "Enable threshold input port")
    if _v is None:
        parts.append("Enable threshold input port = on")
    elif _on(_v):
        parts.append("Enable threshold input port = on")
    else:
        parts.append("Enable threshold input port = off")
    # Modulation：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation")
    if _v in (None, ''):
        parts.append("Number of symbol levels in eye diagram = 2")
    else:
        parts.append("Number of symbol levels in eye diagram = " + _one(_v))
    # Symbol thresholds：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol thresholds")
    if _v in (None, ''):
        parts.append("Symbol thresholds = auto")
    else:
        parts.append("Symbol thresholds = " + _one(_v))
    # Enable clock input port：开关量，if/else 分支
    _v = _get(values, "Enable clock input port")
    if _v is None:
        parts.append("Enable clock input port = on")
    elif _on(_v):
        parts.append("Enable clock input port = on")
    else:
        parts.append("Enable clock input port = off")
    # Clock type：选择量，按文档取值分支
    _v = _get(values, "Clock type")
    if _v is None:
        parts.append("Determine how to sample waveform clock signal = Rising")
    elif _same(_v, "Rising"):
        parts.append("Determine how to sample waveform clock signal = Rising")
    elif _same(_v, "Falling"):
        parts.append("Determine how to sample waveform clock signal = Falling")
    elif _same(_v, "Both"):
        parts.append("Determine how to sample waveform clock signal = Both")
    elif _same(_v, "Times"):
        parts.append("Determine how to sample waveform clock signal = Times")
    else:
        parts.append("Determine how to sample waveform clock signal = " + _one(_v))
    # Clock threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock threshold")
    if _v in (None, ''):
        parts.append("Edge detection threshold for waveform clocks = 0")
    else:
        parts.append("Edge detection threshold for waveform clocks = " + _one(_v))
    # Clock mode：选择量，按文档取值分支
    _v = _get(values, "Clock mode")
    if _v is None:
        parts.append("Represent how data is captured by recovered clock = Clocked")
    elif _same(_v, "Clocked"):
        parts.append("Represent how data is captured by recovered clock = Clocked")
    elif _same(_v, "Ideal"):
        parts.append("Represent how data is captured by recovered clock = Ideal")
    elif _same(_v, "Convolved"):
        parts.append("Represent how data is captured by recovered clock = Convolved")
    else:
        parts.append("Represent how data is captured by recovered clock = " + _one(_v))
    # Clock phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock phase offset")
    if _v in (None, ''):
        parts.append("Phase delay for moving clock = PDF 0")
    else:
        parts.append("Phase delay for moving clock = " + _one(_v))
    # Window phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Window phase offset")
    if _v in (None, ''):
        parts.append("Delay between ideal clock edge and timing origin = 0")
    else:
        parts.append("Delay between ideal clock edge and timing origin = " + _one(_v))
    # Symbols per diagram：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbols per diagram")
    if _v in (None, ''):
        parts.append("Width of eye diagram in symbols = 2")
    else:
        parts.append("Width of eye diagram in symbols = " + _one(_v))
    # Amplitude range：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude range")
    if _v in (None, ''):
        parts.append("Minimum and maximum eye amplitudes in eye diagram = []")
    else:
        parts.append("Minimum and maximum eye amplitudes in eye diagram = " + _one(_v))
    # Amplitude bins：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude bins")
    if _v in (None, ''):
        parts.append("Number of amplitude bins in eye diagram = 257")
    else:
        parts.append("Number of amplitude bins in eye diagram = " + _one(_v))
    # Time bins：要填值或数据，取实例值或占位符
    _v = _get(values, "Time bins")
    if _v in (None, ''):
        parts.append("Number of time bins in eye diagram = 256")
    else:
        parts.append("Number of time bins in eye diagram = " + _one(_v))
    # Hold off time：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time")
    if _v in (None, ''):
        parts.append("Delay before measurement analysis = 0")
    else:
        parts.append("Delay before measurement analysis = " + _one(_v))
    # Symbol time：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol time")
    if _v in (None, ''):
        parts.append("Time for one symbol = 16e-9")
    else:
        parts.append("Time for one symbol = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Time for one sample = [1e-9, 0]")
    else:
        parts.append("Time for one sample = " + _one(_v))
    # Add Metric：按钮型，只有帮助说明
    parts.append("Add new metric to calculate")
    # Remove Selected Metrics：按钮型，只有帮助说明
    parts.append("Remove selected metrics")
    # Store results in base workspace：开关量，if/else 分支
    _v = _get(values, "Store results in base workspace")
    if _v is None:
        parts.append("Store metric results to base workspace = off")
    elif _on(_v):
        parts.append("Store metric results to base workspace = on")
    else:
        parts.append("Store metric results to base workspace = off")
    # Metrics variable name：选择量，按文档取值分支
    _v = _get(values, "Metrics variable name")
    if _v is None:
        parts.append("Name of metrics variable that stores measurement results = ans")
    elif _same(_v, "ans"):
        parts.append("Name of metrics variable that stores measurement results = ans")
    elif _same(_v, "string"):
        parts.append("Name of metrics variable that stores measurement results = string")
    else:
        parts.append("Name of metrics variable that stores measurement results = " + _one(_v))
    # Export to file：按钮型，只有帮助说明
    parts.append("Export simulation results to file")
    # Export to base workspace：按钮型，只有帮助说明
    parts.append("Export simulation results to base workspace")
    # Eye mask type：选择量，按文档取值分支
    _v = _get(values, "Eye mask type")
    if _v is None:
        parts.append("Shape of eye mask = Off")
    elif _same(_v, "Off"):
        parts.append("Shape of eye mask = Off")
    elif _same(_v, "Rectangle"):
        parts.append("Shape of eye mask = Rectangle")
    elif _same(_v, "Diamond"):
        parts.append("Shape of eye mask = Diamond")
    elif _same(_v, "Hexagon"):
        parts.append("Shape of eye mask = Hexagon")
    elif _same(_v, "Custom"):
        parts.append("Shape of eye mask = Custom")
    else:
        parts.append("Shape of eye mask = " + _one(_v))
    # W1 (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "W1 (UI)")
    if _v in (None, ''):
        parts.append("Width of rectangle, diamond, and center of hexagon eye masks = 0.2")
    else:
        parts.append("Width of rectangle, diamond, and center of hexagon eye masks = " + _one(_v))
    # W2 (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "W2 (UI)")
    if _v in (None, ''):
        parts.append("Width of top and bottom of hexagon eye mask = 0.1")
    else:
        parts.append("Width of top and bottom of hexagon eye mask = " + _one(_v))
    # H：要填值或数据，取实例值或占位符
    _v = _get(values, "H")
    if _v in (None, ''):
        parts.append("Height of rectangle, diamond, or hexagon eye masks = 0.1")
    else:
        parts.append("Height of rectangle, diamond, or hexagon eye masks = " + _one(_v))
    # Position mask in eye：选择量，按文档取值分支
    _v = _get(values, "Position mask in eye")
    if _v is None:
        parts.append("Position of origin of shape of mask in eye diagram = At clock")
    elif _same(_v, "At clock"):
        parts.append("Position of origin of shape of mask in eye diagram = At clock")
    elif _same(_v, "For best height margin"):
        parts.append("Position of origin of shape of mask in eye diagram = For best height margin")
    elif _same(_v, "For best width margin"):
        parts.append("Position of origin of shape of mask in eye diagram = For best width margin")
    else:
        parts.append("Position of origin of shape of mask in eye diagram = " + _one(_v))
    # Custom eye mask：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom eye mask")
    if _v in (None, ''):
        parts.append("Define custom eye mask from eye mask object = []")
    else:
        parts.append("Define custom eye mask from eye mask object = " + _one(_v))
    # Margin SER：要填值或数据，取实例值或占位符
    _v = _get(values, "Margin SER")
    if _v in (None, ''):
        parts.append("Symbol error rate to measure eye mask margin = 1e-5")
    else:
        parts.append("Symbol error rate to measure eye mask margin = " + _one(_v))
    # Margin extrapolation：要填值或数据，取实例值或占位符
    _v = _get(values, "Margin extrapolation")
    if _v in (None, ''):
        parts.append("Extrapolation method to generate eye contours = none")
    else:
        parts.append("Extrapolation method to generate eye contours = " + _one(_v))
    # Mask variable name：选择量，按文档取值分支
    _v = _get(values, "Mask variable name")
    if _v is None:
        parts.append("Name of mask variable to export mask = ans")
    elif _same(_v, "ans"):
        parts.append("Name of mask variable to export mask = ans")
    elif _same(_v, "string"):
        parts.append("Name of mask variable to export mask = string")
    else:
        parts.append("Name of mask variable to export mask = " + _one(_v))
    # Export mask to file：按钮型，只有帮助说明
    parts.append("Export mask to file")
    # Export mask to base workspace：按钮型，只有帮助说明
    parts.append("Export mask to base workspace")
    # Show plots at end of simulation：开关量，if/else 分支
    _v = _get(values, "Show plots at end of simulation")
    if _v is None:
        parts.append("Automatically show plots at end of simulation = on")
    elif _on(_v):
        parts.append("Automatically show plots at end of simulation = on")
    else:
        parts.append("Automatically show plots at end of simulation = off")
    # Plot grouping：选择量，按文档取值分支
    _v = _get(values, "Plot grouping")
    if _v is None:
        parts.append("define how plots are grouped together = Subplot on same figure")
    elif _same(_v, "Subplot on same figure"):
        parts.append("define how plots are grouped together = Subplot on same figure")
    elif _same(_v, "One figure per plot"):
        parts.append("define how plots are grouped together = One figure per plot")
    else:
        parts.append("define how plots are grouped together = " + _one(_v))
    # Add Plot：按钮型，只有帮助说明
    parts.append("Add new plot to show")
    # Remove Selected Plots：按钮型，只有帮助说明
    parts.append("Remove selected plots")
    # Show Plots：按钮型，只有帮助说明
    parts.append("Show plots")

