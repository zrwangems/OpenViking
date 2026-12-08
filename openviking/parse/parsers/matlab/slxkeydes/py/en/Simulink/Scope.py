# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Commonly Used Blocks/Scope.md
"""块描述：Scope（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Scope"
TITLE = "Scope"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Scope.md",
    "Simulink/Sinks/Scope.md",
    "Simulink/Sinks/Floating_Scope.md",
    "DSP System Toolbox HDL Support/Sinks/Time_Scope.md",
    "DSP System Toolbox/Sinks/Time_Scope.md",
    "HDL Coder/Commonly Used Blocks/Scope.md",
    "HDL Coder/Sinks/Scope.md",
    "HDL Coder/Sinks/Floating_Scope.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display signals generated during simulation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Simulink® Scope block and DSP System Toolbox™ Time Scope block display time domain signals. The two blocks have identical functionality, but different default settings. The Time Scope is optimized for discrete time processing."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Signal or signals to visualize scalar | vector | matrix | array | bus | nonvirtual bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Open at simulation start", "Open at simulation start", "Specify when scope opens off", "choice", "(default for Scope)"),
    ("Display the full path", "Display the full path", "Display block path on scope title bar", "toggle", "off"),
    ("Number of input ports", "Number of input ports", "Number of input ports on scope", "value", "1"),
    ("Display grid", "Display grid", "Dimensions of display grid", "value", "[1, 1]"),
    ("Input processing", "Input processing", "Sample- or frame-based processing Elements as channels", "value", "(sample based) (default for Scope)"),
    ("Maximize axes", "Maximize axes", "Maximize size of plots Off", "choice", "(default for Scope)"),
    ("Sample time", "Sample time", "Simulation interval between scope updates -1", "value", "(for inherited)"),
    ("Time span", "Time span", "Length of x -axis to display", "choice", "Auto"),
    ("Overrun action", "Overrun action", "Display data beyond visible x -axis", "choice", "Wrap"),
    ("Time units", "Time units", "x -axis units None", "value", "(default for Scope)"),
    ("Time display offset", "Time display offset", "x -axis offset", "value", "0"),
    ("T-axis and ticks labels", "T-axis and ticks labels", "Display of x -axis", "value", "(time) and tick labels Bottom displays only (default for Scope)"),
    ("Time offset view", "Time offset view", "Show time offset on status bar", "toggle", "on"),
    ("Show time-axis label", "Show time-axis label", "Display or hide x -axis labels off", "choice", "(default for Scope)"),
    ("Scale Y-axis limits", "Scale Y-axis limits", "y -axis scaling mode", "choice", "Manual"),
    ("Y-axis limits do not shrink", "Y-axis limits do not shrink", "Allow y -axis range limits to increase", "toggle", "on"),
    ("Number of updates", "Number of updates", "Number of updates before scaling", "value", "10"),
    ("Scale Y-axis limits at stop", "Scale Y-axis limits at stop", "Scale y -axis limits when simulation stops", "toggle", "on"),
    ("Y-axis data range (%)", "Y-axis data range (%)", "Percent of y -axis to use for plotting", "value", "80"),
    ("Y-axis align", "Y-axis align", "Alignment along y -axis", "choice", "Center"),
    ("Scale X-axis limits", "Scale X-axis limits", "Scale x -axis range limits", "toggle", "off"),
    ("X-axis data range (%)", "X-axis data range (%)", "Percent of x -axis to use for plotting", "value", "100"),
    ("X-axis align", "X-axis align", "Alignment along x -axis", "choice", "Center"),
    ("Limit data points to last", "Limit data points to last", "Limit buffered data points or frames", "toggle", "off"),
    ("Max points", "Max points", "Maximum number of data points to save", "value", "5000"),
    ("Decimation", "Decimation", "Reduce amount of scope data to display and save", "toggle", "off"),
    ("Decimation value", "Decimation value", "Decimation value", "value", "2"),
    ("Log data to workspace", "Log data to workspace", "Save data to MATLAB workspace", "toggle", "off"),
    ("Variable name", "Variable name", "Name of saved data variable", "value", "ScopeData"),
    ("Save format", "Save format", "MATLAB variable format", "value", "Dataset"),
    ("Plot type", "Plot type", "Type of plot Auto", "choice", "(default for Scope)"),
    ("Axes background", "Axes background", "Background color for individual displays", "choice", "black"),
    ("Axes and grid", "Axes and grid", "Axes, grid, and label color for individual displays", "choice", "gray"),
    ("Scope background", "Scope background", "Background color for scope window", "choice", "black"),
    ("Preserve colors for copy", "Preserve colors for copy", "Preserve colors when copying scope", "toggle", "off"),
    ("Active Display", "Active Display", "Active display", "value", "1"),
    ("Line", "Line", "Line to change", "choice", "Channel 1"),
    ("Style", "Style", "Line style", "choice", "-"),
    ("Width", "Width", "Line width", "value", "1.5"),
    ("Marker", "Marker", "Data point marker style", "choice", "none"),
    ("Color", "Color", "Line color", "choice", "yellow"),
    ("Line visible", "Line visible", "Line visibility", "toggle", "on"),
    ("Y-axis label", "Y-axis label", "Y-axis label none", "value", "(default for Scope)"),
    ("Y-axis limits", "Y-axis limits", "Y-axis limits", "value", "[ -10 10 ]"),
    ("Title", "Title", "Display name", "value", "%<SignalLabel>"),
    ("Show legend", "Show legend", "Display signal legend", "toggle", "off"),
    ("Show grid", "Show grid", "Show internal grid lines", "toggle", "on"),
    ("Plot as magnitude-phase", "Plot as magnitude-phase", "Split display into magnitude and phase plots", "toggle", "off"),
    ("Display Grid", "Display Grid", "Display layout 1-by-1", "choice", "display"),
    ("Dock", "Dock", "Dock the scope into scope container Dock", "choice", "Scope"),
    ("Undock", "Undock", "Undock the scope from the scope container", "choice", "Undock"),
    ("Dock New Scopes on Open", "Dock New Scopes on Open", "Add new scopes to the container on open", "toggle", "off"),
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
    # Open at simulation start：选择量，按文档取值分支
    _v = _get(values, "Open at simulation start")
    if _v is None:
        parts.append("Specify when scope opens off = (default for Scope)")
    elif _same(_v, "(default for Scope)"):
        parts.append("Specify when scope opens off = (default for Scope)")
    elif _same(_v, "on (default for Time Scope)"):
        parts.append("Specify when scope opens off = on (default for Time Scope)")
    else:
        parts.append("Specify when scope opens off = " + _one(_v))
    # Display the full path：开关量，if/else 分支
    _v = _get(values, "Display the full path")
    if _v is None:
        parts.append("Display block path on scope title bar = off")
    elif _on(_v):
        parts.append("Display block path on scope title bar = on")
    else:
        parts.append("Display block path on scope title bar = off")
    # Number of input ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input ports")
    if _v in (None, ''):
        parts.append("Number of input ports on scope = 1")
    else:
        parts.append("Number of input ports on scope = " + _one(_v))
    # Display grid：要填值或数据，取实例值或占位符
    _v = _get(values, "Display grid")
    if _v in (None, ''):
        parts.append("Dimensions of display grid = [1, 1]")
    else:
        parts.append("Dimensions of display grid = " + _one(_v))
    # Input processing：要填值或数据，取实例值或占位符
    _v = _get(values, "Input processing")
    if _v in (None, ''):
        parts.append("Sample- or frame-based processing Elements as channels = (sample based) (default for Scope)")
    else:
        parts.append("Sample- or frame-based processing Elements as channels = " + _one(_v))
    # Maximize axes：选择量，按文档取值分支
    _v = _get(values, "Maximize axes")
    if _v is None:
        parts.append("Maximize size of plots Off = (default for Scope)")
    elif _same(_v, "(default for Scope)"):
        parts.append("Maximize size of plots Off = (default for Scope)")
    elif _same(_v, "Auto (default for Time Scope)"):
        parts.append("Maximize size of plots Off = Auto (default for Time Scope)")
    elif _same(_v, "On"):
        parts.append("Maximize size of plots Off = On")
    else:
        parts.append("Maximize size of plots Off = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Simulation interval between scope updates -1 = (for inherited)")
    else:
        parts.append("Simulation interval between scope updates -1 = " + _one(_v))
    # Time span：选择量，按文档取值分支
    _v = _get(values, "Time span")
    if _v is None:
        parts.append("Length of x -axis to display = Auto")
    elif _same(_v, "Auto"):
        parts.append("Length of x -axis to display = Auto")
    elif _same(_v, "One frame period"):
        parts.append("Length of x -axis to display = One frame period")
    else:
        parts.append("Length of x -axis to display = " + _one(_v))
    # Overrun action：选择量，按文档取值分支
    _v = _get(values, "Overrun action")
    if _v is None:
        parts.append("Display data beyond visible x -axis = Wrap")
    elif _same(_v, "Wrap"):
        parts.append("Display data beyond visible x -axis = Wrap")
    elif _same(_v, "Scroll"):
        parts.append("Display data beyond visible x -axis = Scroll")
    else:
        parts.append("Display data beyond visible x -axis = " + _one(_v))
    # Time units：要填值或数据，取实例值或占位符
    _v = _get(values, "Time units")
    if _v in (None, ''):
        parts.append("x -axis units None = (default for Scope)")
    else:
        parts.append("x -axis units None = " + _one(_v))
    # Time display offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Time display offset")
    if _v in (None, ''):
        parts.append("x -axis offset = 0")
    else:
        parts.append("x -axis offset = " + _one(_v))
    # T-axis and ticks labels：要填值或数据，取实例值或占位符
    _v = _get(values, "T-axis and ticks labels")
    if _v in (None, ''):
        parts.append("Display of x -axis = (time) and tick labels Bottom displays only (default for Scope)")
    else:
        parts.append("Display of x -axis = " + _one(_v))
    # Time offset view：开关量，if/else 分支
    _v = _get(values, "Time offset view")
    if _v is None:
        parts.append("Show time offset on status bar = on")
    elif _on(_v):
        parts.append("Show time offset on status bar = on")
    else:
        parts.append("Show time offset on status bar = off")
    # Show time-axis label：选择量，按文档取值分支
    _v = _get(values, "Show time-axis label")
    if _v is None:
        parts.append("Display or hide x -axis labels off = (default for Scope)")
    elif _same(_v, "(default for Scope)"):
        parts.append("Display or hide x -axis labels off = (default for Scope)")
    elif _same(_v, "on (default for Time Scope)"):
        parts.append("Display or hide x -axis labels off = on (default for Time Scope)")
    else:
        parts.append("Display or hide x -axis labels off = " + _one(_v))
    # Scale Y-axis limits：选择量，按文档取值分支
    _v = _get(values, "Scale Y-axis limits")
    if _v is None:
        parts.append("y -axis scaling mode = Manual")
    elif _same(_v, "Manual"):
        parts.append("y -axis scaling mode = Manual")
    elif _same(_v, "Auto"):
        parts.append("y -axis scaling mode = Auto")
    elif _same(_v, "After N Updates"):
        parts.append("y -axis scaling mode = After N Updates")
    else:
        parts.append("y -axis scaling mode = " + _one(_v))
    # Y-axis limits do not shrink：开关量，if/else 分支
    _v = _get(values, "Y-axis limits do not shrink")
    if _v is None:
        parts.append("Allow y -axis range limits to increase = on")
    elif _on(_v):
        parts.append("Allow y -axis range limits to increase = on")
    else:
        parts.append("Allow y -axis range limits to increase = off")
    # Number of updates：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of updates")
    if _v in (None, ''):
        parts.append("Number of updates before scaling = 10")
    else:
        parts.append("Number of updates before scaling = " + _one(_v))
    # Scale Y-axis limits at stop：开关量，if/else 分支
    _v = _get(values, "Scale Y-axis limits at stop")
    if _v is None:
        parts.append("Scale y -axis limits when simulation stops = on")
    elif _on(_v):
        parts.append("Scale y -axis limits when simulation stops = on")
    else:
        parts.append("Scale y -axis limits when simulation stops = off")
    # Y-axis data range (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-axis data range (%)")
    if _v in (None, ''):
        parts.append("Percent of y -axis to use for plotting = 80")
    else:
        parts.append("Percent of y -axis to use for plotting = " + _one(_v))
    # Y-axis align：选择量，按文档取值分支
    _v = _get(values, "Y-axis align")
    if _v is None:
        parts.append("Alignment along y -axis = Center")
    elif _same(_v, "Center"):
        parts.append("Alignment along y -axis = Center")
    elif _same(_v, "Top"):
        parts.append("Alignment along y -axis = Top")
    elif _same(_v, "Bottom"):
        parts.append("Alignment along y -axis = Bottom")
    else:
        parts.append("Alignment along y -axis = " + _one(_v))
    # Scale X-axis limits：开关量，if/else 分支
    _v = _get(values, "Scale X-axis limits")
    if _v is None:
        parts.append("Scale x -axis range limits = off")
    elif _on(_v):
        parts.append("Scale x -axis range limits = on")
    else:
        parts.append("Scale x -axis range limits = off")
    # X-axis data range (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "X-axis data range (%)")
    if _v in (None, ''):
        parts.append("Percent of x -axis to use for plotting = 100")
    else:
        parts.append("Percent of x -axis to use for plotting = " + _one(_v))
    # X-axis align：选择量，按文档取值分支
    _v = _get(values, "X-axis align")
    if _v is None:
        parts.append("Alignment along x -axis = Center")
    elif _same(_v, "Center"):
        parts.append("Alignment along x -axis = Center")
    elif _same(_v, "Left"):
        parts.append("Alignment along x -axis = Left")
    elif _same(_v, "Right"):
        parts.append("Alignment along x -axis = Right")
    else:
        parts.append("Alignment along x -axis = " + _one(_v))
    # Limit data points to last：开关量，if/else 分支
    _v = _get(values, "Limit data points to last")
    if _v is None:
        parts.append("Limit buffered data points or frames = off")
    elif _on(_v):
        parts.append("Limit buffered data points or frames = on")
    else:
        parts.append("Limit buffered data points or frames = off")
    # Max points：要填值或数据，取实例值或占位符
    _v = _get(values, "Max points")
    if _v in (None, ''):
        parts.append("Maximum number of data points to save = 5000")
    else:
        parts.append("Maximum number of data points to save = " + _one(_v))
    # Decimation：开关量，if/else 分支
    _v = _get(values, "Decimation")
    if _v is None:
        parts.append("Reduce amount of scope data to display and save = off")
    elif _on(_v):
        parts.append("Reduce amount of scope data to display and save = on")
    else:
        parts.append("Reduce amount of scope data to display and save = off")
    # Decimation value：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation value")
    if _v in (None, ''):
        parts.append("Decimation value = 2")
    else:
        parts.append("Decimation value = " + _one(_v))
    # Log data to workspace：开关量，if/else 分支
    _v = _get(values, "Log data to workspace")
    if _v is None:
        parts.append("Save data to MATLAB workspace = off")
    elif _on(_v):
        parts.append("Save data to MATLAB workspace = on")
    else:
        parts.append("Save data to MATLAB workspace = off")
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("Name of saved data variable = ScopeData")
    else:
        parts.append("Name of saved data variable = " + _one(_v))
    # Save format：要填值或数据，取实例值或占位符
    _v = _get(values, "Save format")
    if _v in (None, ''):
        parts.append("MATLAB variable format = Dataset")
    else:
        parts.append("MATLAB variable format = " + _one(_v))
    # Plot type：选择量，按文档取值分支
    _v = _get(values, "Plot type")
    if _v is None:
        parts.append("Type of plot Auto = (default for Scope)")
    elif _same(_v, "(default for Scope)"):
        parts.append("Type of plot Auto = (default for Scope)")
    elif _same(_v, "Line (default for Time Scope)"):
        parts.append("Type of plot Auto = Line (default for Time Scope)")
    elif _same(_v, "Stairs"):
        parts.append("Type of plot Auto = Stairs")
    elif _same(_v, "Stem"):
        parts.append("Type of plot Auto = Stem")
    else:
        parts.append("Type of plot Auto = " + _one(_v))
    # Axes background：选择量，按文档取值分支
    _v = _get(values, "Axes background")
    if _v is None:
        parts.append("Background color for individual displays = black")
    elif _same(_v, "black"):
        parts.append("Background color for individual displays = black")
    elif _same(_v, "color"):
        parts.append("Background color for individual displays = color")
    else:
        parts.append("Background color for individual displays = " + _one(_v))
    # Axes and grid：选择量，按文档取值分支
    _v = _get(values, "Axes and grid")
    if _v is None:
        parts.append("Axes, grid, and label color for individual displays = gray")
    elif _same(_v, "gray"):
        parts.append("Axes, grid, and label color for individual displays = gray")
    elif _same(_v, "color"):
        parts.append("Axes, grid, and label color for individual displays = color")
    else:
        parts.append("Axes, grid, and label color for individual displays = " + _one(_v))
    # Scope background：选择量，按文档取值分支
    _v = _get(values, "Scope background")
    if _v is None:
        parts.append("Background color for scope window = black")
    elif _same(_v, "black"):
        parts.append("Background color for scope window = black")
    elif _same(_v, "color"):
        parts.append("Background color for scope window = color")
    else:
        parts.append("Background color for scope window = " + _one(_v))
    # Preserve colors for copy：开关量，if/else 分支
    _v = _get(values, "Preserve colors for copy")
    if _v is None:
        parts.append("Preserve colors when copying scope = off")
    elif _on(_v):
        parts.append("Preserve colors when copying scope = on")
    else:
        parts.append("Preserve colors when copying scope = off")
    # Active Display：要填值或数据，取实例值或占位符
    _v = _get(values, "Active Display")
    if _v in (None, ''):
        parts.append("Active display = 1")
    else:
        parts.append("Active display = " + _one(_v))
    # Line：选择量，按文档取值分支
    _v = _get(values, "Line")
    if _v is None:
        parts.append("Line to change = Channel 1")
    elif _same(_v, "Channel 1"):
        parts.append("Line to change = Channel 1")
    elif _same(_v, "channel name"):
        parts.append("Line to change = channel name")
    else:
        parts.append("Line to change = " + _one(_v))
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
    # Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Width")
    if _v in (None, ''):
        parts.append("Line width = 1.5")
    else:
        parts.append("Line width = " + _one(_v))
    # Marker：选择量，按文档取值分支
    _v = _get(values, "Marker")
    if _v is None:
        parts.append("Data point marker style = none")
    elif _same(_v, "none"):
        parts.append("Data point marker style = none")
    elif _same(_v, "o"):
        parts.append("Data point marker style = o")
    elif _same(_v, "+"):
        parts.append("Data point marker style = +")
    elif _same(_v, "x"):
        parts.append("Data point marker style = x")
    else:
        parts.append("Data point marker style = " + _one(_v))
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
    # Line visible：开关量，if/else 分支
    _v = _get(values, "Line visible")
    if _v is None:
        parts.append("Line visibility = on")
    elif _on(_v):
        parts.append("Line visibility = on")
    else:
        parts.append("Line visibility = off")
    # Y-axis label：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-axis label")
    if _v in (None, ''):
        parts.append("Y-axis label none = (default for Scope)")
    else:
        parts.append("Y-axis label none = " + _one(_v))
    # Y-axis limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-axis limits")
    if _v in (None, ''):
        parts.append("Y-axis limits = [ -10 10 ]")
    else:
        parts.append("Y-axis limits = " + _one(_v))
    # Title：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v in (None, ''):
        parts.append("Display name = %<SignalLabel>")
    else:
        parts.append("Display name = " + _one(_v))
    # Show legend：开关量，if/else 分支
    _v = _get(values, "Show legend")
    if _v is None:
        parts.append("Display signal legend = off")
    elif _on(_v):
        parts.append("Display signal legend = on")
    else:
        parts.append("Display signal legend = off")
    # Show grid：开关量，if/else 分支
    _v = _get(values, "Show grid")
    if _v is None:
        parts.append("Show internal grid lines = on")
    elif _on(_v):
        parts.append("Show internal grid lines = on")
    else:
        parts.append("Show internal grid lines = off")
    # Plot as magnitude-phase：开关量，if/else 分支
    _v = _get(values, "Plot as magnitude-phase")
    if _v is None:
        parts.append("Split display into magnitude and phase plots = off")
    elif _on(_v):
        parts.append("Split display into magnitude and phase plots = on")
    else:
        parts.append("Split display into magnitude and phase plots = off")
    # Display Grid：选择量，按文档取值分支
    _v = _get(values, "Display Grid")
    if _v is None:
        parts.append("Display layout 1-by-1 = display")
    elif _same(_v, "display"):
        parts.append("Display layout 1-by-1 = display")
    elif _same(_v, "an arrangement of m -by- n axes"):
        parts.append("Display layout 1-by-1 = an arrangement of m -by- n axes")
    else:
        parts.append("Display layout 1-by-1 = " + _one(_v))
    # Dock：选择量，按文档取值分支
    _v = _get(values, "Dock")
    if _v is None:
        parts.append("Dock the scope into scope container Dock = Scope")
    elif _same(_v, "Scope"):
        parts.append("Dock the scope into scope container Dock = Scope")
    elif _same(_v, "Dock All Scopes"):
        parts.append("Dock the scope into scope container Dock = Dock All Scopes")
    else:
        parts.append("Dock the scope into scope container Dock = " + _one(_v))
    # Undock：选择量，按文档取值分支
    _v = _get(values, "Undock")
    if _v is None:
        parts.append("Undock the scope from the scope container = Undock")
    elif _same(_v, "Undock"):
        parts.append("Undock the scope from the scope container = Undock")
    elif _same(_v, "Undock All"):
        parts.append("Undock the scope from the scope container = Undock All")
    else:
        parts.append("Undock the scope from the scope container = " + _one(_v))
    # Dock New Scopes on Open：开关量，if/else 分支
    _v = _get(values, "Dock New Scopes on Open")
    if _v is None:
        parts.append("Add new scopes to the container on open = off")
    elif _on(_v):
        parts.append("Add new scopes to the container on open = on")
    else:
        parts.append("Add new scopes to the container on open = off")

