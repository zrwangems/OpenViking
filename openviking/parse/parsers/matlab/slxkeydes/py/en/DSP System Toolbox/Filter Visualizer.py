# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Sinks/Filter_Visualizer.md
"""块描述：Filter Visualizer（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Filter Visualizer"
TITLE = "Filter Visualizer"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Sinks/Filter_Visualizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display magnitude and phase response of time-varying digital filters"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Filter Visualizer block displays the magnitude response and phase response of time-varying digital filters or time-varying filter coefficients."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Num", "input", "Numerator coefficients column vector | row vector | L -by-3 matrix | L -by-5 matrix"),
    ("Den", "input", "Denominator coefficients column vector | row vector | L -by-3 matrix | L -by-5 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Num Filters", "Num Filters", "Number of filters to display", "value", "1"),
    ("Filter Type", "Filter Type", "Type of filter response", "choice", "FIR"),
    ("Legend", "Legend", "Display signal legend", "toggle", "off"),
    ("Magnitude Phase", "Magnitude Phase", "Plot magnitude and phase response of filter button", "action", None),
    ("FFT Length", "FFT Length", "FFT length", "value", "2048"),
    ("Normalized Frequency", "Normalized Frequency", "Display the frequency response in normalized units", "toggle", "on"),
    ("Sample Rate (Hz)", "Sample Rate (Hz)", "Sample rate in", "value", "Hz 44100"),
    ("Range", "Range", "Frequency range", "value", "[0,1]"),
    ("Display Unit", "Display Unit", "Magnitude units Magnitude", "choice", "(dB)"),
    ("Display Precision", "Display Precision", "Precision of data in scope display", "value", "4"),
    ("Title", "Title", "Display title character", "value", None),
    ("X-Scale", "X-Scale", "Scale of frequency axis", "choice", "Linear"),
    ("Y-Limits", "Y-Limits", "y -axis limits", "choice", "[ −25 25 ]"),
    ("Show Grid", "Show Grid", "Show internal grid lines", "toggle", "on"),
    ("Plot Type", "Plot Type", "Type of plot", "choice", "Line"),
    ("Font Size", "Font Size", "Font size of labels", "value", "8.5"),
    ("Background", "Background", "Window background", "choice", "black"),
    ("Axes", "Axes", "Axes background color", "choice", "black"),
    ("Labels", "Labels", "Color of labels", "choice", "gray"),
    ("Line", "Line", "Filter for line property settings filter names", "value", None),
    ("Visible", "Visible", "Filter visibility", "toggle", "on"),
    ("Style", "Style", "Line style", "choice", "-"),
    ("Width", "Width", "Line width", "choice", "1.5"),
    ("Marker", "Marker", "Data point markers", "choice", "None"),
    ("Color", "Color", "Line color", "choice", "yellow"),
    ("Copy to Clipboard", "Copy to Clipboard", "Send display to clipboard button", "action", None),
    ("Preserve Colors", "Preserve Colors", "Preserve colors when copying to clipboard", "toggle", "off"),
    ("Print", "Print", "Print display button", "action", None),
    ("Channel", "Channel", "Filter for which to obtain measurements", "choice", "Filter"),
    ("Data Cursors", "Data Cursors", "Enable cursor measurements button", "action", None),
    ("Snap to data", "Snap to data", "Snap cursors to data", "toggle", "off"),
    ("Lock cursor spacing", "Lock cursor spacing", "Lock cursor spacing", "toggle", "off"),
    ("Peak Finder", "Peak Finder", "Enable peak finder measurements button", "action", None),
    ("Num Peaks", "Num Peaks", "Maximum number of peaks to show", "value", "3"),
    ("Min Height", "Min Height", "Level above which scope detects peaks", "value", "-Inf"),
    ("Min Distance", "Min Distance", "Minimum number of samples between adjacent peaks", "value", "1"),
    ("Threshold", "Threshold", "Minimum difference in height of peak and its neighboring samples", "value", "0"),
    ("Label Peaks", "Label Peaks", "Label peaks button", "action", None),
    ("Filter Names", "Filter Names", "Input filter names", "value", "[]"),
    ("Maximize Axes", "Maximize Axes", "Maximize size of plots", "choice", "Auto"),
    ("Axes Scaling", "Axes Scaling", "Y-axis scaling mode", "choice", "Auto"),
    ("Number of Updates", "Number of Updates", "Number of updates before scaling", "value", "100"),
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
    # Num Filters：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Filters")
    if _v in (None, ''):
        parts.append("Number of filters to display = 1")
    else:
        parts.append("Number of filters to display = " + _one(_v))
    # Filter Type：选择量，按文档取值分支
    _v = _get(values, "Filter Type")
    if _v is None:
        parts.append("Type of filter response = FIR")
    elif _same(_v, "FIR"):
        parts.append("Type of filter response = FIR")
    elif _same(_v, "IIR"):
        parts.append("Type of filter response = IIR")
    else:
        parts.append("Type of filter response = " + _one(_v))
    # Legend：开关量，if/else 分支
    _v = _get(values, "Legend")
    if _v is None:
        parts.append("Display signal legend = off")
    elif _on(_v):
        parts.append("Display signal legend = on")
    else:
        parts.append("Display signal legend = off")
    # Magnitude Phase：按钮型，只有帮助说明
    parts.append("Plot magnitude and phase response of filter")
    # FFT Length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT Length")
    if _v in (None, ''):
        parts.append("FFT length = 2048")
    else:
        parts.append("FFT length = " + _one(_v))
    # Normalized Frequency：开关量，if/else 分支
    _v = _get(values, "Normalized Frequency")
    if _v is None:
        parts.append("Display the frequency response in normalized units = on")
    elif _on(_v):
        parts.append("Display the frequency response in normalized units = on")
    else:
        parts.append("Display the frequency response in normalized units = off")
    # Sample Rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate in = Hz 44100")
    else:
        parts.append("Sample rate in = " + _one(_v))
    # Range：要填值或数据，取实例值或占位符
    _v = _get(values, "Range")
    if _v in (None, ''):
        parts.append("Frequency range = [0,1]")
    else:
        parts.append("Frequency range = " + _one(_v))
    # Display Unit：选择量，按文档取值分支
    _v = _get(values, "Display Unit")
    if _v is None:
        parts.append("Magnitude units Magnitude = (dB)")
    elif _same(_v, "(dB)"):
        parts.append("Magnitude units Magnitude = (dB)")
    elif _same(_v, "Magnitude"):
        parts.append("Magnitude units Magnitude = Magnitude")
    elif _same(_v, "Magnitude squared"):
        parts.append("Magnitude units Magnitude = Magnitude squared")
    else:
        parts.append("Magnitude units Magnitude = " + _one(_v))
    # Display Precision：要填值或数据，取实例值或占位符
    _v = _get(values, "Display Precision")
    if _v in (None, ''):
        parts.append("Precision of data in scope display = 4")
    else:
        parts.append("Precision of data in scope display = " + _one(_v))
    # Title：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v not in (None, ''):
        parts.append("Display title character = " + _one(_v))
    # X-Scale：选择量，按文档取值分支
    _v = _get(values, "X-Scale")
    if _v is None:
        parts.append("Scale of frequency axis = Linear")
    elif _same(_v, "Linear"):
        parts.append("Scale of frequency axis = Linear")
    elif _same(_v, "Log"):
        parts.append("Scale of frequency axis = Log")
    else:
        parts.append("Scale of frequency axis = " + _one(_v))
    # Y-Limits：选择量，按文档取值分支
    _v = _get(values, "Y-Limits")
    if _v is None:
        parts.append("y -axis limits = [ −25 25 ]")
    elif _same(_v, "[ −25 25 ]"):
        parts.append("y -axis limits = [ −25 25 ]")
    elif _same(_v, "[ ymin ymax ]"):
        parts.append("y -axis limits = [ ymin ymax ]")
    else:
        parts.append("y -axis limits = " + _one(_v))
    # Show Grid：开关量，if/else 分支
    _v = _get(values, "Show Grid")
    if _v is None:
        parts.append("Show internal grid lines = on")
    elif _on(_v):
        parts.append("Show internal grid lines = on")
    else:
        parts.append("Show internal grid lines = off")
    # Plot Type：选择量，按文档取值分支
    _v = _get(values, "Plot Type")
    if _v is None:
        parts.append("Type of plot = Line")
    elif _same(_v, "Line"):
        parts.append("Type of plot = Line")
    elif _same(_v, "Stairs"):
        parts.append("Type of plot = Stairs")
    elif _same(_v, "Stem"):
        parts.append("Type of plot = Stem")
    else:
        parts.append("Type of plot = " + _one(_v))
    # Font Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Font Size")
    if _v in (None, ''):
        parts.append("Font size of labels = 8.5")
    else:
        parts.append("Font size of labels = " + _one(_v))
    # Background：选择量，按文档取值分支
    _v = _get(values, "Background")
    if _v is None:
        parts.append("Window background = black")
    elif _same(_v, "black"):
        parts.append("Window background = black")
    elif _same(_v, "color picker"):
        parts.append("Window background = color picker")
    else:
        parts.append("Window background = " + _one(_v))
    # Axes：选择量，按文档取值分支
    _v = _get(values, "Axes")
    if _v is None:
        parts.append("Axes background color = black")
    elif _same(_v, "black"):
        parts.append("Axes background color = black")
    elif _same(_v, "color picker"):
        parts.append("Axes background color = color picker")
    else:
        parts.append("Axes background color = " + _one(_v))
    # Labels：选择量，按文档取值分支
    _v = _get(values, "Labels")
    if _v is None:
        parts.append("Color of labels = gray")
    elif _same(_v, "gray"):
        parts.append("Color of labels = gray")
    elif _same(_v, "color picker"):
        parts.append("Color of labels = color picker")
    else:
        parts.append("Color of labels = " + _one(_v))
    # Line：要填值或数据，取实例值或占位符
    _v = _get(values, "Line")
    if _v not in (None, ''):
        parts.append("Filter for line property settings filter names = " + _one(_v))
    # Visible：开关量，if/else 分支
    _v = _get(values, "Visible")
    if _v is None:
        parts.append("Filter visibility = on")
    elif _on(_v):
        parts.append("Filter visibility = on")
    else:
        parts.append("Filter visibility = off")
    # Style：选择量，按文档取值分支
    _v = _get(values, "Style")
    if _v is None:
        parts.append("Line style = -")
    elif _same(_v, "-"):
        parts.append("Line style = -")
    elif _same(_v, ":"):
        parts.append("Line style = :")
    elif _same(_v, "-."):
        parts.append("Line style = -.")
    elif _same(_v, "--"):
        parts.append("Line style = --")
    elif _same(_v, "None"):
        parts.append("Line style = None")
    else:
        parts.append("Line style = " + _one(_v))
    # Width：选择量，按文档取值分支
    _v = _get(values, "Width")
    if _v is None:
        parts.append("Line width = 1.5")
    elif _same(_v, "1.5"):
        parts.append("Line width = 1.5")
    elif _same(_v, "0.5"):
        parts.append("Line width = 0.5")
    elif _same(_v, "1"):
        parts.append("Line width = 1")
    elif _same(_v, "2"):
        parts.append("Line width = 2")
    else:
        parts.append("Line width = " + _one(_v))
    # Marker：选择量，按文档取值分支
    _v = _get(values, "Marker")
    if _v is None:
        parts.append("Data point markers = None")
    elif _same(_v, "None"):
        parts.append("Data point markers = None")
    elif _same(_v, "+"):
        parts.append("Data point markers = +")
    elif _same(_v, "x"):
        parts.append("Data point markers = x")
    else:
        parts.append("Data point markers = " + _one(_v))
    # Color：选择量，按文档取值分支
    _v = _get(values, "Color")
    if _v is None:
        parts.append("Line color = yellow")
    elif _same(_v, "yellow"):
        parts.append("Line color = yellow")
    elif _same(_v, "color picker"):
        parts.append("Line color = color picker")
    else:
        parts.append("Line color = " + _one(_v))
    # Copy to Clipboard：按钮型，只有帮助说明
    parts.append("Send display to clipboard")
    # Preserve Colors：开关量，if/else 分支
    _v = _get(values, "Preserve Colors")
    if _v is None:
        parts.append("Preserve colors when copying to clipboard = off")
    elif _on(_v):
        parts.append("Preserve colors when copying to clipboard = on")
    else:
        parts.append("Preserve colors when copying to clipboard = off")
    # Print：按钮型，只有帮助说明
    parts.append("Print display")
    # Channel：选择量，按文档取值分支
    _v = _get(values, "Channel")
    if _v is None:
        parts.append("Filter for which to obtain measurements = Filter")
    elif _same(_v, "Filter"):
        parts.append("Filter for which to obtain measurements = Filter")
    elif _same(_v, "filter name"):
        parts.append("Filter for which to obtain measurements = filter name")
    else:
        parts.append("Filter for which to obtain measurements = " + _one(_v))
    # Data Cursors：按钮型，只有帮助说明
    parts.append("Enable cursor measurements")
    # Snap to data：开关量，if/else 分支
    _v = _get(values, "Snap to data")
    if _v is None:
        parts.append("Snap cursors to data = off")
    elif _on(_v):
        parts.append("Snap cursors to data = on")
    else:
        parts.append("Snap cursors to data = off")
    # Lock cursor spacing：开关量，if/else 分支
    _v = _get(values, "Lock cursor spacing")
    if _v is None:
        parts.append("Lock cursor spacing = off")
    elif _on(_v):
        parts.append("Lock cursor spacing = on")
    else:
        parts.append("Lock cursor spacing = off")
    # Peak Finder：按钮型，只有帮助说明
    parts.append("Enable peak finder measurements")
    # Num Peaks：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Peaks")
    if _v in (None, ''):
        parts.append("Maximum number of peaks to show = 3")
    else:
        parts.append("Maximum number of peaks to show = " + _one(_v))
    # Min Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Min Height")
    if _v in (None, ''):
        parts.append("Level above which scope detects peaks = -Inf")
    else:
        parts.append("Level above which scope detects peaks = " + _one(_v))
    # Min Distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Min Distance")
    if _v in (None, ''):
        parts.append("Minimum number of samples between adjacent peaks = 1")
    else:
        parts.append("Minimum number of samples between adjacent peaks = " + _one(_v))
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("Minimum difference in height of peak and its neighboring samples = 0")
    else:
        parts.append("Minimum difference in height of peak and its neighboring samples = " + _one(_v))
    # Label Peaks：按钮型，只有帮助说明
    parts.append("Label peaks")
    # Filter Names：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter Names")
    if _v in (None, ''):
        parts.append("Input filter names = []")
    else:
        parts.append("Input filter names = " + _one(_v))
    # Maximize Axes：选择量，按文档取值分支
    _v = _get(values, "Maximize Axes")
    if _v is None:
        parts.append("Maximize size of plots = Auto")
    elif _same(_v, "Auto"):
        parts.append("Maximize size of plots = Auto")
    elif _same(_v, "Off"):
        parts.append("Maximize size of plots = Off")
    elif _same(_v, "On"):
        parts.append("Maximize size of plots = On")
    else:
        parts.append("Maximize size of plots = " + _one(_v))
    # Axes Scaling：选择量，按文档取值分支
    _v = _get(values, "Axes Scaling")
    if _v is None:
        parts.append("Y-axis scaling mode = Auto")
    elif _same(_v, "Auto"):
        parts.append("Y-axis scaling mode = Auto")
    elif _same(_v, "Manual"):
        parts.append("Y-axis scaling mode = Manual")
    elif _same(_v, "Updates"):
        parts.append("Y-axis scaling mode = Updates")
    elif _same(_v, "OnceAtStop"):
        parts.append("Y-axis scaling mode = OnceAtStop")
    else:
        parts.append("Y-axis scaling mode = " + _one(_v))
    # Number of Updates：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Updates")
    if _v in (None, ''):
        parts.append("Number of updates before scaling = 100")
    else:
        parts.append("Number of updates before scaling = " + _one(_v))

