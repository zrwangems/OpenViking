# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox HDL Support/Comm Sinks/Eye_Diagram.md
"""块描述：EyeDiagramBlock（Communications Toolbox HDL Support，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EyeDiagramBlock"
TITLE = "Eye Diagram"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Sinks/Eye_Diagram.md",
    "Communications Toolbox/Comm Sinks/Eye_Diagram.md",
    "Mixed-Signal Blockset/Utilities/Eye_Diagram.md",
    "SerDes Toolbox/Utilities/Eye_Diagram.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "(Removed) Display eye diagram of time-domain signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Eye Diagram block displays multiple traces of a modulated signal to produce an eye diagram. You can use the block to reveal the modulation characteristics of the signal, such as the effects of pulse shaping or channel distortions. ."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal scalar | column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Display mode", "Display mode", "Display mode", "choice", "Line plot"),
    ("Enable measurements", "Enable measurements", "Enable measurements", "toggle", "off"),
    ("Show horizontal (jitter) histogram", "Show horizontal (jitter) histogram", "Display jitter histogram", "toggle", "off"),
    ("Show vertical (noise) histogram", "Show vertical (noise) histogram", "Display noise histogram", "toggle", "off"),
    ("Do not show horizontal or vertical histogram", "Do not show horizontal or vertical histogram", "Do not show horizontal or vertical histogram", "toggle", "on"),
    ("Show horizontal bathtub curve", "Show horizontal bathtub curve", "Show horizontal bathtub curve", "toggle", "off"),
    ("Show vertical bathtub curve", "Show vertical bathtub curve", "Show vertical bathtub curve", "toggle", "off"),
    ("Eye diagram to display", "Eye diagram to display", "Eye diagram to display", "choice", "Real only"),
    ("Color fading", "Color fading", "Color fading", "toggle", "off"),
    ("Samples per symbol", "Samples per symbol", "Samples per symbol", "value", "8"),
    ("Sample offset", "Sample offset", "Sample offset", "value", "0"),
    ("Symbols per trace", "Symbols per trace", "Symbols per trace", "value", "2"),
    ("Traces to display", "Traces to display", "Number of traces to display", "value", "40"),
    ("Title", "Title", "Title label None", "value", None),
    ("Show grid", "Show grid", "Toggle scope grid", "toggle", "on"),
    ("Y-limits (Minimum)", "Y-limits (Minimum)", "Lower limit of y -axis", "value", "-1.1"),
    ("Y-limits (Maximum)", "Y-limits (Maximum)", "Upper limit of y -axis", "value", "1.1"),
    ("Real axis label", "Real axis label", "Real axis label Real Amplitude", "value", None),
    ("Imaginary axis label", "Imaginary axis label", "Imaginary axis label Imaginary Amplitude", "value", None),
    ("Oversampling method", "Oversampling method", "Oversampling method", "choice", "None"),
    ("Color scale", "Color scale", "Color scale", "choice", "Linear"),
    ("Export measurements, histograms and bathtub curves", "Export measurements, histograms and bathtub curves", "Export measurements, histograms and bathtub curves", "choice", "Off"),
    ("Variable name", "Variable name", "Variable name EyeData", "value", None),
    ("Figure color", "Figure color", "Figure color black", "value", None),
    ("Axes colors", "Axes colors", "Axes colors", "choice", "black"),
    ("Line", "Line", "Line style, thickness and color for line plots", "choice", "continuous"),
    ("Marker", "Marker", "Data point marker", "choice", "None"),
    ("Colormap", "Colormap", "Colormap for histograms", "value", "Hot"),
    ("Eye level boundaries", "Eye level boundaries", "Time range for calculating eye levels", "value", "[40 60]"),
    ("Decision boundary", "Decision boundary", "Amplitude level threshold", "value", "0"),
    ("Rise/Fall thresholds", "Rise/Fall thresholds", "Amplitude levels of the rise and fall transitions", "value", "[10 90]"),
    ("Hysteresis", "Hysteresis", "Amplitude tolerance of the horizontal crossings", "value", "0"),
    ("BER threshold", "BER threshold", "BER used for eye measurements", "value", "1e-12"),
    ("Bathtub BERs", "Bathtub BERs", "BER values used to calculate openings of bathtub curves", "value", "[0.5 0.1 0.01 0.001 0.0001 1e-05 1e-06 1e-07 1e-08 1e-09 1e-10 1e-11 1e-12]"),
    ("Measurement delay", "Measurement delay", "Duration of initial data discarded from measurements", "value", "0"),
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
    # Display mode：选择量，按文档取值分支
    _v = _get(values, "Display mode")
    if _v is None:
        parts.append("Display mode = Line plot")
    elif _same(_v, "Line plot"):
        parts.append("Display mode = Line plot")
    elif _same(_v, "2D color Histogram"):
        parts.append("Display mode = 2D color Histogram")
    else:
        parts.append("Display mode = " + _one(_v))
    # Enable measurements：开关量，if/else 分支
    _v = _get(values, "Enable measurements")
    if _v is None:
        parts.append("Enable measurements = off")
    elif _on(_v):
        parts.append("Enable measurements = on")
    else:
        parts.append("Enable measurements = off")
    # Show horizontal (jitter) histogram：开关量，if/else 分支
    _v = _get(values, "Show horizontal (jitter) histogram")
    if _v is None:
        parts.append("Display jitter histogram = off")
    elif _on(_v):
        parts.append("Display jitter histogram = on")
    else:
        parts.append("Display jitter histogram = off")
    # Show vertical (noise) histogram：开关量，if/else 分支
    _v = _get(values, "Show vertical (noise) histogram")
    if _v is None:
        parts.append("Display noise histogram = off")
    elif _on(_v):
        parts.append("Display noise histogram = on")
    else:
        parts.append("Display noise histogram = off")
    # Do not show horizontal or vertical histogram：开关量，if/else 分支
    _v = _get(values, "Do not show horizontal or vertical histogram")
    if _v is None:
        parts.append("Do not show horizontal or vertical histogram = on")
    elif _on(_v):
        parts.append("Do not show horizontal or vertical histogram = on")
    else:
        parts.append("Do not show horizontal or vertical histogram = off")
    # Show horizontal bathtub curve：开关量，if/else 分支
    _v = _get(values, "Show horizontal bathtub curve")
    if _v is None:
        parts.append("Show horizontal bathtub curve = off")
    elif _on(_v):
        parts.append("Show horizontal bathtub curve = on")
    else:
        parts.append("Show horizontal bathtub curve = off")
    # Show vertical bathtub curve：开关量，if/else 分支
    _v = _get(values, "Show vertical bathtub curve")
    if _v is None:
        parts.append("Show vertical bathtub curve = off")
    elif _on(_v):
        parts.append("Show vertical bathtub curve = on")
    else:
        parts.append("Show vertical bathtub curve = off")
    # Eye diagram to display：选择量，按文档取值分支
    _v = _get(values, "Eye diagram to display")
    if _v is None:
        parts.append("Eye diagram to display = Real only")
    elif _same(_v, "Real only"):
        parts.append("Eye diagram to display = Real only")
    elif _same(_v, "Real and imaginary"):
        parts.append("Eye diagram to display = Real and imaginary")
    else:
        parts.append("Eye diagram to display = " + _one(_v))
    # Color fading：开关量，if/else 分支
    _v = _get(values, "Color fading")
    if _v is None:
        parts.append("Color fading = off")
    elif _on(_v):
        parts.append("Color fading = on")
    else:
        parts.append("Color fading = off")
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("Samples per symbol = 8")
    else:
        parts.append("Samples per symbol = " + _one(_v))
    # Sample offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample offset")
    if _v in (None, ''):
        parts.append("Sample offset = 0")
    else:
        parts.append("Sample offset = " + _one(_v))
    # Symbols per trace：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbols per trace")
    if _v in (None, ''):
        parts.append("Symbols per trace = 2")
    else:
        parts.append("Symbols per trace = " + _one(_v))
    # Traces to display：要填值或数据，取实例值或占位符
    _v = _get(values, "Traces to display")
    if _v in (None, ''):
        parts.append("Number of traces to display = 40")
    else:
        parts.append("Number of traces to display = " + _one(_v))
    # Title：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v not in (None, ''):
        parts.append("Title label None = " + _one(_v))
    # Show grid：开关量，if/else 分支
    _v = _get(values, "Show grid")
    if _v is None:
        parts.append("Toggle scope grid = on")
    elif _on(_v):
        parts.append("Toggle scope grid = on")
    else:
        parts.append("Toggle scope grid = off")
    # Y-limits (Minimum)：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-limits (Minimum)")
    if _v in (None, ''):
        parts.append("Lower limit of y -axis = -1.1")
    else:
        parts.append("Lower limit of y -axis = " + _one(_v))
    # Y-limits (Maximum)：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-limits (Maximum)")
    if _v in (None, ''):
        parts.append("Upper limit of y -axis = 1.1")
    else:
        parts.append("Upper limit of y -axis = " + _one(_v))
    # Real axis label：要填值或数据，取实例值或占位符
    _v = _get(values, "Real axis label")
    if _v not in (None, ''):
        parts.append("Real axis label Real Amplitude = " + _one(_v))
    # Imaginary axis label：要填值或数据，取实例值或占位符
    _v = _get(values, "Imaginary axis label")
    if _v not in (None, ''):
        parts.append("Imaginary axis label Imaginary Amplitude = " + _one(_v))
    # Oversampling method：选择量，按文档取值分支
    _v = _get(values, "Oversampling method")
    if _v is None:
        parts.append("Oversampling method = None")
    elif _same(_v, "None"):
        parts.append("Oversampling method = None")
    elif _same(_v, "Input interpolation"):
        parts.append("Oversampling method = Input interpolation")
    elif _same(_v, "Histogram interpolation"):
        parts.append("Oversampling method = Histogram interpolation")
    else:
        parts.append("Oversampling method = " + _one(_v))
    # Color scale：选择量，按文档取值分支
    _v = _get(values, "Color scale")
    if _v is None:
        parts.append("Color scale = Linear")
    elif _same(_v, "Linear"):
        parts.append("Color scale = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("Color scale = Logarithmic")
    else:
        parts.append("Color scale = " + _one(_v))
    # Export measurements, histograms and bathtub curves：选择量，按文档取值分支
    _v = _get(values, "Export measurements, histograms and bathtub curves")
    if _v is None:
        parts.append("Export measurements, histograms and bathtub curves = Off")
    elif _same(_v, "Off"):
        parts.append("Export measurements, histograms and bathtub curves = Off")
    else:
        parts.append("Export measurements, histograms and bathtub curves = " + _one(_v))
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v not in (None, ''):
        parts.append("Variable name EyeData = " + _one(_v))
    # Figure color：要填值或数据，取实例值或占位符
    _v = _get(values, "Figure color")
    if _v not in (None, ''):
        parts.append("Figure color black = " + _one(_v))
    # Axes colors：选择量，按文档取值分支
    _v = _get(values, "Axes colors")
    if _v is None:
        parts.append("Axes colors = black")
    elif _same(_v, "black"):
        parts.append("Axes colors = black")
    elif _same(_v, "gray"):
        parts.append("Axes colors = gray")
    else:
        parts.append("Axes colors = " + _one(_v))
    # Line：选择量，按文档取值分支
    _v = _get(values, "Line")
    if _v is None:
        parts.append("Line style, thickness and color for line plots = continuous")
    elif _same(_v, "continuous"):
        parts.append("Line style, thickness and color for line plots = continuous")
    elif _same(_v, "0.5"):
        parts.append("Line style, thickness and color for line plots = 0.5")
    elif _same(_v, "yellow"):
        parts.append("Line style, thickness and color for line plots = yellow")
    else:
        parts.append("Line style, thickness and color for line plots = " + _one(_v))
    # Marker：选择量，按文档取值分支
    _v = _get(values, "Marker")
    if _v is None:
        parts.append("Data point marker = None")
    elif _same(_v, "None"):
        parts.append("Data point marker = None")
    else:
        parts.append("Data point marker = " + _one(_v))
    # Colormap：要填值或数据，取实例值或占位符
    _v = _get(values, "Colormap")
    if _v in (None, ''):
        parts.append("Colormap for histograms = Hot")
    else:
        parts.append("Colormap for histograms = " + _one(_v))
    # Eye level boundaries：要填值或数据，取实例值或占位符
    _v = _get(values, "Eye level boundaries")
    if _v in (None, ''):
        parts.append("Time range for calculating eye levels = [40 60]")
    else:
        parts.append("Time range for calculating eye levels = " + _one(_v))
    # Decision boundary：要填值或数据，取实例值或占位符
    _v = _get(values, "Decision boundary")
    if _v in (None, ''):
        parts.append("Amplitude level threshold = 0")
    else:
        parts.append("Amplitude level threshold = " + _one(_v))
    # Rise/Fall thresholds：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/Fall thresholds")
    if _v in (None, ''):
        parts.append("Amplitude levels of the rise and fall transitions = [10 90]")
    else:
        parts.append("Amplitude levels of the rise and fall transitions = " + _one(_v))
    # Hysteresis：要填值或数据，取实例值或占位符
    _v = _get(values, "Hysteresis")
    if _v in (None, ''):
        parts.append("Amplitude tolerance of the horizontal crossings = 0")
    else:
        parts.append("Amplitude tolerance of the horizontal crossings = " + _one(_v))
    # BER threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "BER threshold")
    if _v in (None, ''):
        parts.append("BER used for eye measurements = 1e-12")
    else:
        parts.append("BER used for eye measurements = " + _one(_v))
    # Bathtub BERs：要填值或数据，取实例值或占位符
    _v = _get(values, "Bathtub BERs")
    if _v in (None, ''):
        parts.append("BER values used to calculate openings of bathtub curves = [0.5 0.1 0.01 0.001 0.0001 1e-05 1e-06 1e-07 1e-08 1e-09 1e-10 1e-11 1e-12]")
    else:
        parts.append("BER values used to calculate openings of bathtub curves = " + _one(_v))
    # Measurement delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurement delay")
    if _v in (None, ''):
        parts.append("Duration of initial data discarded from measurements = 0")
    else:
        parts.append("Duration of initial data discarded from measurements = " + _one(_v))

