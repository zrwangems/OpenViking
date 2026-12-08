# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Dashboard/Dashboard_Scope.md
"""块描述：DashboardScope（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DashboardScope"
TITLE = "Dashboard Scope"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Dashboard/Dashboard_Scope.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Trace signals on scope display during simulation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Dashboard Scope block plots connected signals during simulation on a scope display. You can use the Dashboard Scope block with other dashboard blocks to build an interactive dashboard of controls and indicators for your model."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection", "Connection", "Signals to connect and display signal connection options", "value", None),
    ("Line Style", "Line Style", "Line style and color for connected signals line style and color options", "value", None),
    ("Time Span", "Time Span", "Time axis span", "value", "auto"),
    ("Update Mode", "Update Mode", "Display update behavior", "choice", "Wrap"),
    ("Min", "Min", "Vertical axis minimum", "value", "-3"),
    ("Max", "Max", "Vertical axis maximum", "value", "3"),
    ("Normalize y-axis limits", "Normalize y-axis limits", "Option to normalize y -axis", "toggle", "off"),
    ("Scale axes limits at stop", "Scale axes limits at stop", "Option to perform fit-to-view upon simulation stop", "toggle", "on"),
    ("Show \"Double-click to connect\" message", "Show \"Double-click to connect\" message", "Connection instructions visibility", "toggle", "on"),
    ("Ticks", "Ticks", "Axes tick positions", "choice", "Outside"),
    ("Tick Labels", "Tick Labels", "Tick label visibility", "choice", "All"),
    ("Legend", "Legend", "Legend position", "choice", "Top"),
    ("Horizontal", "Horizontal", "Horizontal grid line visibility", "toggle", "on"),
    ("Vertical", "Vertical", "Vertical grid line visibility", "toggle", "on"),
    ("Border", "Border", "Plot border visibility", "toggle", "on"),
    ("Markers", "Markers", "Option to show signal data markers", "toggle", "off"),
    ("Foreground Color", "Foreground Color", "Grid lines color [r g b] vector", "value", None),
    ("Font Color", "Font Color", "Ticks and tick labels color [r g b] vector", "value", None),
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
    # Connection：要填值或数据，取实例值或占位符
    _v = _get(values, "Connection")
    if _v not in (None, ''):
        parts.append("Signals to connect and display signal connection options = " + _one(_v))
    # Line Style：要填值或数据，取实例值或占位符
    _v = _get(values, "Line Style")
    if _v not in (None, ''):
        parts.append("Line style and color for connected signals line style and color options = " + _one(_v))
    # Time Span：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Span")
    if _v in (None, ''):
        parts.append("Time axis span = auto")
    else:
        parts.append("Time axis span = " + _one(_v))
    # Update Mode：选择量，按文档取值分支
    _v = _get(values, "Update Mode")
    if _v is None:
        parts.append("Display update behavior = Wrap")
    elif _same(_v, "Wrap"):
        parts.append("Display update behavior = Wrap")
    elif _same(_v, "Scroll"):
        parts.append("Display update behavior = Scroll")
    else:
        parts.append("Display update behavior = " + _one(_v))
    # Min：要填值或数据，取实例值或占位符
    _v = _get(values, "Min")
    if _v in (None, ''):
        parts.append("Vertical axis minimum = -3")
    else:
        parts.append("Vertical axis minimum = " + _one(_v))
    # Max：要填值或数据，取实例值或占位符
    _v = _get(values, "Max")
    if _v in (None, ''):
        parts.append("Vertical axis maximum = 3")
    else:
        parts.append("Vertical axis maximum = " + _one(_v))
    # Normalize y-axis limits：开关量，if/else 分支
    _v = _get(values, "Normalize y-axis limits")
    if _v is None:
        parts.append("Option to normalize y -axis = off")
    elif _on(_v):
        parts.append("Option to normalize y -axis = on")
    else:
        parts.append("Option to normalize y -axis = off")
    # Scale axes limits at stop：开关量，if/else 分支
    _v = _get(values, "Scale axes limits at stop")
    if _v is None:
        parts.append("Option to perform fit-to-view upon simulation stop = on")
    elif _on(_v):
        parts.append("Option to perform fit-to-view upon simulation stop = on")
    else:
        parts.append("Option to perform fit-to-view upon simulation stop = off")
    # Show "Double-click to connect" message：开关量，if/else 分支
    _v = _get(values, "Show \"Double-click to connect\" message")
    if _v is None:
        parts.append("Connection instructions visibility = on")
    elif _on(_v):
        parts.append("Connection instructions visibility = on")
    else:
        parts.append("Connection instructions visibility = off")
    # Ticks：选择量，按文档取值分支
    _v = _get(values, "Ticks")
    if _v is None:
        parts.append("Axes tick positions = Outside")
    elif _same(_v, "Outside"):
        parts.append("Axes tick positions = Outside")
    elif _same(_v, "Inside"):
        parts.append("Axes tick positions = Inside")
    elif _same(_v, "None"):
        parts.append("Axes tick positions = None")
    else:
        parts.append("Axes tick positions = " + _one(_v))
    # Tick Labels：选择量，按文档取值分支
    _v = _get(values, "Tick Labels")
    if _v is None:
        parts.append("Tick label visibility = All")
    elif _same(_v, "All"):
        parts.append("Tick label visibility = All")
    elif _same(_v, "T-Axis"):
        parts.append("Tick label visibility = T-Axis")
    elif _same(_v, "Y-Axis"):
        parts.append("Tick label visibility = Y-Axis")
    elif _same(_v, "None"):
        parts.append("Tick label visibility = None")
    else:
        parts.append("Tick label visibility = " + _one(_v))
    # Legend：选择量，按文档取值分支
    _v = _get(values, "Legend")
    if _v is None:
        parts.append("Legend position = Top")
    elif _same(_v, "Top"):
        parts.append("Legend position = Top")
    elif _same(_v, "Right"):
        parts.append("Legend position = Right")
    elif _same(_v, "Inside top"):
        parts.append("Legend position = Inside top")
    elif _same(_v, "Inside right"):
        parts.append("Legend position = Inside right")
    elif _same(_v, "Hide"):
        parts.append("Legend position = Hide")
    else:
        parts.append("Legend position = " + _one(_v))
    # Horizontal：开关量，if/else 分支
    _v = _get(values, "Horizontal")
    if _v is None:
        parts.append("Horizontal grid line visibility = on")
    elif _on(_v):
        parts.append("Horizontal grid line visibility = on")
    else:
        parts.append("Horizontal grid line visibility = off")
    # Vertical：开关量，if/else 分支
    _v = _get(values, "Vertical")
    if _v is None:
        parts.append("Vertical grid line visibility = on")
    elif _on(_v):
        parts.append("Vertical grid line visibility = on")
    else:
        parts.append("Vertical grid line visibility = off")
    # Border：开关量，if/else 分支
    _v = _get(values, "Border")
    if _v is None:
        parts.append("Plot border visibility = on")
    elif _on(_v):
        parts.append("Plot border visibility = on")
    else:
        parts.append("Plot border visibility = off")
    # Markers：开关量，if/else 分支
    _v = _get(values, "Markers")
    if _v is None:
        parts.append("Option to show signal data markers = off")
    elif _on(_v):
        parts.append("Option to show signal data markers = on")
    else:
        parts.append("Option to show signal data markers = off")
    # Foreground Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Foreground Color")
    if _v not in (None, ''):
        parts.append("Grid lines color [r g b] vector = " + _one(_v))
    # Font Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Font Color")
    if _v not in (None, ''):
        parts.append("Ticks and tick labels color [r g b] vector = " + _one(_v))

