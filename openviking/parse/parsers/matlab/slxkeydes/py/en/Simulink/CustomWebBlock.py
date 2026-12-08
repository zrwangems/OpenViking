# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Dashboard/Customizable Blocks/Circular_Gauge.md
"""块描述：CustomWebBlock（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CustomWebBlock"
TITLE = "Circular Gauge"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Dashboard/Customizable Blocks/Circular_Gauge.md",
    "Simulink/Dashboard/Customizable Blocks/Horizontal_Gauge.md",
    "Simulink/Dashboard/Customizable Blocks/Vertical_Gauge.md",
    "Simulink/Dashboard/Customizable Blocks/Display.md",
    "Simulink/Dashboard/Customizable Blocks/Half_Gauge.md",
    "Simulink/Dashboard/Customizable Blocks/Lamp.md",
    "Simulink/Dashboard/Customizable Blocks/Quarter_Gauge.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display signal value during simulation on circular gauge with customizable appearance"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "During simulation, the Circular Gauge block displays the value of the connected signal on a circular gauge that you can design to look like a gauge in a real system."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection", "Connection", "Signal to connect and display signal connection options", "value", None),
    ("Minimum", "Minimum", "Minimum tick mark value", "value", "0"),
    ("Maximum", "Maximum", "Maximum tick mark value", "value", "100"),
    ("Tick Interval", "Tick Interval", "Interval between major tick marks", "value", "auto"),
    ("Direction", "Direction", "Direction of increasing scale values", "choice", "Clockwise"),
    ("Label", "Label", "Position of label displaying name of connected element", "choice", "Hide"),
    ("Lock Aspect Ratio", "Lock Aspect Ratio", "Option to maintain block aspect ratio", "toggle", "on"),
    ("Scale Colors", "Scale Colors", "Color indications on gauge scale colors for scale ranges", "value", None),
    ("Origin", "Origin", "Value on scale from which needle moves and value bar grows", "value", "auto"),
    ("Arc", "Arc", "Arc length of scale", "value", "270"),
    ("Start Angle", "Start Angle", "Angular location of scale minimum", "value", "135"),
    ("Inner Radius", "Inner Radius", "Radius of free end of scale tick marks scalar", "value", None),
    ("Outer Radius", "Outer Radius", "Span line radius scalar", "value", None),
    ("X Offset", "X Offset", "Horizontal offset of left edge of scale bounding box from left edge of block scalar", "value", None),
    ("Y Offset", "Y Offset", "Vertical offset of top edge of scale bounding box from top edge of block scalar", "value", None),
    ("Width", "Width", "Scale width scalar", "value", None),
    ("Height", "Height", "Scale height scalar", "value", None),
    ("Tick Color", "Tick Color", "Color of scale tick marks, span line, and block name [r g b] vector", "value", None),
    ("Minor Tick Height", "Minor Tick Height", "Height of minor tick marks on scale", "value", "1"),
    ("Label Color", "Label Color", "Scale label font color [r g b] vector", "value", None),
    ("Label Radius", "Label Radius", "Distance of scale labels from scale center scalar", "value", None),
    ("Rotate Image", "Rotate Image", "Rotation of needle image", "value", "180"),
    ("Offset from Center", "Offset from Center", "Offset of needle image center from scale center", "value", "0"),
    ("Use Background Color", "Use Background Color", "Option to specify solid block background color", "toggle", "off"),
    ("Color", "Color", "Block background color [r g b] vector", "value", None),
    ("Opacity", "Opacity", "Block background opacity", "value", "1"),
    ("Corner radius", "Corner radius", "Offset of outer edge of area with block background color from tick marks scalar", "value", None),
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
        parts.append("Signal to connect and display signal connection options = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum tick mark value = 0")
    else:
        parts.append("Minimum tick mark value = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum tick mark value = 100")
    else:
        parts.append("Maximum tick mark value = " + _one(_v))
    # Tick Interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Tick Interval")
    if _v in (None, ''):
        parts.append("Interval between major tick marks = auto")
    else:
        parts.append("Interval between major tick marks = " + _one(_v))
    # Direction：选择量，按文档取值分支
    _v = _get(values, "Direction")
    if _v is None:
        parts.append("Direction of increasing scale values = Clockwise")
    elif _same(_v, "Clockwise"):
        parts.append("Direction of increasing scale values = Clockwise")
    elif _same(_v, "Counterclockwise"):
        parts.append("Direction of increasing scale values = Counterclockwise")
    else:
        parts.append("Direction of increasing scale values = " + _one(_v))
    # Label：选择量，按文档取值分支
    _v = _get(values, "Label")
    if _v is None:
        parts.append("Position of label displaying name of connected element = Hide")
    elif _same(_v, "Hide"):
        parts.append("Position of label displaying name of connected element = Hide")
    elif _same(_v, "Bottom"):
        parts.append("Position of label displaying name of connected element = Bottom")
    elif _same(_v, "Top"):
        parts.append("Position of label displaying name of connected element = Top")
    else:
        parts.append("Position of label displaying name of connected element = " + _one(_v))
    # Lock Aspect Ratio：开关量，if/else 分支
    _v = _get(values, "Lock Aspect Ratio")
    if _v is None:
        parts.append("Option to maintain block aspect ratio = on")
    elif _on(_v):
        parts.append("Option to maintain block aspect ratio = on")
    else:
        parts.append("Option to maintain block aspect ratio = off")
    # Scale Colors：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale Colors")
    if _v not in (None, ''):
        parts.append("Color indications on gauge scale colors for scale ranges = " + _one(_v))
    # Origin：要填值或数据，取实例值或占位符
    _v = _get(values, "Origin")
    if _v in (None, ''):
        parts.append("Value on scale from which needle moves and value bar grows = auto")
    else:
        parts.append("Value on scale from which needle moves and value bar grows = " + _one(_v))
    # Arc：要填值或数据，取实例值或占位符
    _v = _get(values, "Arc")
    if _v in (None, ''):
        parts.append("Arc length of scale = 270")
    else:
        parts.append("Arc length of scale = " + _one(_v))
    # Start Angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Start Angle")
    if _v in (None, ''):
        parts.append("Angular location of scale minimum = 135")
    else:
        parts.append("Angular location of scale minimum = " + _one(_v))
    # Inner Radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Inner Radius")
    if _v not in (None, ''):
        parts.append("Radius of free end of scale tick marks scalar = " + _one(_v))
    # Outer Radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Outer Radius")
    if _v not in (None, ''):
        parts.append("Span line radius scalar = " + _one(_v))
    # X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "X Offset")
    if _v not in (None, ''):
        parts.append("Horizontal offset of left edge of scale bounding box from left edge of block scalar = " + _one(_v))
    # Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Y Offset")
    if _v not in (None, ''):
        parts.append("Vertical offset of top edge of scale bounding box from top edge of block scalar = " + _one(_v))
    # Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Width")
    if _v not in (None, ''):
        parts.append("Scale width scalar = " + _one(_v))
    # Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Height")
    if _v not in (None, ''):
        parts.append("Scale height scalar = " + _one(_v))
    # Tick Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Tick Color")
    if _v not in (None, ''):
        parts.append("Color of scale tick marks, span line, and block name [r g b] vector = " + _one(_v))
    # Minor Tick Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Minor Tick Height")
    if _v in (None, ''):
        parts.append("Height of minor tick marks on scale = 1")
    else:
        parts.append("Height of minor tick marks on scale = " + _one(_v))
    # Label Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Label Color")
    if _v not in (None, ''):
        parts.append("Scale label font color [r g b] vector = " + _one(_v))
    # Label Radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Label Radius")
    if _v not in (None, ''):
        parts.append("Distance of scale labels from scale center scalar = " + _one(_v))
    # Rotate Image：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotate Image")
    if _v in (None, ''):
        parts.append("Rotation of needle image = 180")
    else:
        parts.append("Rotation of needle image = " + _one(_v))
    # Offset from Center：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset from Center")
    if _v in (None, ''):
        parts.append("Offset of needle image center from scale center = 0")
    else:
        parts.append("Offset of needle image center from scale center = " + _one(_v))
    # Use Background Color：开关量，if/else 分支
    _v = _get(values, "Use Background Color")
    if _v is None:
        parts.append("Option to specify solid block background color = off")
    elif _on(_v):
        parts.append("Option to specify solid block background color = on")
    else:
        parts.append("Option to specify solid block background color = off")
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v not in (None, ''):
        parts.append("Block background color [r g b] vector = " + _one(_v))
    # Opacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("Block background opacity = 1")
    else:
        parts.append("Block background opacity = " + _one(_v))
    # Corner radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Corner radius")
    if _v not in (None, ''):
        parts.append("Offset of outer edge of area with block background color from tick marks scalar = " + _one(_v))

