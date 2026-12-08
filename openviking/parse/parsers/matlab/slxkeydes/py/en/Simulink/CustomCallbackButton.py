# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Dashboard/Callback_Button.md
"""块描述：CustomCallbackButton（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CustomCallbackButton"
TITLE = "Callback Button"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Dashboard/Callback_Button.md",
    "Simulink/Dashboard/Customizable Blocks/Callback_Button.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Execute MATLAB code using button"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Callback Button block runs MATLAB® code in response to a click (immediate release of the pointer) or a press (delayed release of the pointer). You can specify different code for the click than the press."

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
    ("Button Type", "Button Type", "Button response to click", "choice", "Momentary"),
    ("Text", "Text", "Button label text", "value", "'Callback Button'"),
    ("Lock Aspect Ratio", "Lock Aspect Ratio", "Option to maintain block aspect ratio", "toggle", "on"),
    ("ClickFcn", "ClickFcn", "MATLAB code that executes in response to click MATLAB code", "value", None),
    ("PressFcn", "PressFcn", "MATLAB code that executes in response to press MATLAB code", "value", None),
    ("Press Delay (ms)", "Press Delay (ms)", "Time to hold button for press", "value", "500"),
    ("Repeat Interval (ms)", "Repeat Interval (ms)", "Time interval to repeat", "value", "PressFcn code 0"),
    ("Select State", "Select State", "Selection of state to configure", "choice", "Default"),
    ("Color", "Color", "Label font color [r g b] vector", "value", None),
    ("Horizontal Alignment", "Horizontal Alignment", "Horizontal alignment of label and icon pair with block", "choice", "Left"),
    ("Vertical Alignment", "Vertical Alignment", "Vertical alignment of label and icon pair with block", "choice", "Center"),
    ("Icon and Label X Offset", "Icon and Label X Offset", "Horizontal offset of icon and label pair from block", "value", "0"),
    ("Icon and Label Y Offset", "Icon and Label Y Offset", "Vertical offset of icon and label pair from block", "value", "0"),
    ("Icon Placement", "Icon Placement", "Placement of icon relative to label", "choice", "Left"),
    ("Icon Width", "Icon Width", "Icon width scalar", "value", None),
    ("Icon Height", "Icon Height", "Icon height scalar", "value", None),
    ("Image X Offset", "Image X Offset", "Horizontal offset of left edge of image from left edge of block scalar", "value", None),
    ("Image Y Offset", "Image Y Offset", "Vertical offset of top edge of image from top edge of block scalar", "value", None),
    ("Image Width", "Image Width", "Image width scalar", "value", None),
    ("Image Height", "Image Height", "Image height scalar", "value", None),
    ("Use Background Color", "Use Background Color", "Option to specify solid background color for button", "toggle", "on"),
    ("Opacity", "Opacity", "Button background opacity", "value", "1"),
    ("Corner Radius", "Corner Radius", "Corner radius of area with button background color scalar", "value", None),
    ("X Offset", "X Offset", "Horizontal offset of left edge of foreground image from left edge of block scalar", "value", None),
    ("Y Offset", "Y Offset", "Vertical offset of top edge of foreground image from top edge of block scalar", "value", None),
    ("Width", "Width", "Foreground image width scalar", "value", None),
    ("Height", "Height", "Foreground image height scalar", "value", None),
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
    # Button Type：选择量，按文档取值分支
    _v = _get(values, "Button Type")
    if _v is None:
        parts.append("Button response to click = Momentary")
    elif _same(_v, "Momentary"):
        parts.append("Button response to click = Momentary")
    elif _same(_v, "Latch"):
        parts.append("Button response to click = Latch")
    else:
        parts.append("Button response to click = " + _one(_v))
    # Text：要填值或数据，取实例值或占位符
    _v = _get(values, "Text")
    if _v in (None, ''):
        parts.append("Button label text = 'Callback Button'")
    else:
        parts.append("Button label text = " + _one(_v))
    # Lock Aspect Ratio：开关量，if/else 分支
    _v = _get(values, "Lock Aspect Ratio")
    if _v is None:
        parts.append("Option to maintain block aspect ratio = on")
    elif _on(_v):
        parts.append("Option to maintain block aspect ratio = on")
    else:
        parts.append("Option to maintain block aspect ratio = off")
    # ClickFcn：要填值或数据，取实例值或占位符
    _v = _get(values, "ClickFcn")
    if _v not in (None, ''):
        parts.append("MATLAB code that executes in response to click MATLAB code = " + _one(_v))
    # PressFcn：要填值或数据，取实例值或占位符
    _v = _get(values, "PressFcn")
    if _v not in (None, ''):
        parts.append("MATLAB code that executes in response to press MATLAB code = " + _one(_v))
    # Press Delay (ms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Press Delay (ms)")
    if _v in (None, ''):
        parts.append("Time to hold button for press = 500")
    else:
        parts.append("Time to hold button for press = " + _one(_v))
    # Repeat Interval (ms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Repeat Interval (ms)")
    if _v in (None, ''):
        parts.append("Time interval to repeat = PressFcn code 0")
    else:
        parts.append("Time interval to repeat = " + _one(_v))
    # Select State：选择量，按文档取值分支
    _v = _get(values, "Select State")
    if _v is None:
        parts.append("Selection of state to configure = Default")
    elif _same(_v, "Default"):
        parts.append("Selection of state to configure = Default")
    elif _same(_v, "Pressed"):
        parts.append("Selection of state to configure = Pressed")
    elif _same(_v, "Latched"):
        parts.append("Selection of state to configure = Latched")
    elif _same(_v, "Latched and Pressed"):
        parts.append("Selection of state to configure = Latched and Pressed")
    else:
        parts.append("Selection of state to configure = " + _one(_v))
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v not in (None, ''):
        parts.append("Label font color [r g b] vector = " + _one(_v))
    # Horizontal Alignment：选择量，按文档取值分支
    _v = _get(values, "Horizontal Alignment")
    if _v is None:
        parts.append("Horizontal alignment of label and icon pair with block = Left")
    elif _same(_v, "Left"):
        parts.append("Horizontal alignment of label and icon pair with block = Left")
    elif _same(_v, "Center"):
        parts.append("Horizontal alignment of label and icon pair with block = Center")
    elif _same(_v, "Right"):
        parts.append("Horizontal alignment of label and icon pair with block = Right")
    else:
        parts.append("Horizontal alignment of label and icon pair with block = " + _one(_v))
    # Vertical Alignment：选择量，按文档取值分支
    _v = _get(values, "Vertical Alignment")
    if _v is None:
        parts.append("Vertical alignment of label and icon pair with block = Center")
    elif _same(_v, "Center"):
        parts.append("Vertical alignment of label and icon pair with block = Center")
    elif _same(_v, "Bottom"):
        parts.append("Vertical alignment of label and icon pair with block = Bottom")
    elif _same(_v, "Top"):
        parts.append("Vertical alignment of label and icon pair with block = Top")
    else:
        parts.append("Vertical alignment of label and icon pair with block = " + _one(_v))
    # Icon and Label X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon and Label X Offset")
    if _v in (None, ''):
        parts.append("Horizontal offset of icon and label pair from block = 0")
    else:
        parts.append("Horizontal offset of icon and label pair from block = " + _one(_v))
    # Icon and Label Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon and Label Y Offset")
    if _v in (None, ''):
        parts.append("Vertical offset of icon and label pair from block = 0")
    else:
        parts.append("Vertical offset of icon and label pair from block = " + _one(_v))
    # Icon Placement：选择量，按文档取值分支
    _v = _get(values, "Icon Placement")
    if _v is None:
        parts.append("Placement of icon relative to label = Left")
    elif _same(_v, "Left"):
        parts.append("Placement of icon relative to label = Left")
    elif _same(_v, "Top"):
        parts.append("Placement of icon relative to label = Top")
    elif _same(_v, "Right"):
        parts.append("Placement of icon relative to label = Right")
    elif _same(_v, "Bottom"):
        parts.append("Placement of icon relative to label = Bottom")
    else:
        parts.append("Placement of icon relative to label = " + _one(_v))
    # Icon Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon Width")
    if _v not in (None, ''):
        parts.append("Icon width scalar = " + _one(_v))
    # Icon Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon Height")
    if _v not in (None, ''):
        parts.append("Icon height scalar = " + _one(_v))
    # Image X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Image X Offset")
    if _v not in (None, ''):
        parts.append("Horizontal offset of left edge of image from left edge of block scalar = " + _one(_v))
    # Image Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Image Y Offset")
    if _v not in (None, ''):
        parts.append("Vertical offset of top edge of image from top edge of block scalar = " + _one(_v))
    # Image Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Image Width")
    if _v not in (None, ''):
        parts.append("Image width scalar = " + _one(_v))
    # Image Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Image Height")
    if _v not in (None, ''):
        parts.append("Image height scalar = " + _one(_v))
    # Use Background Color：开关量，if/else 分支
    _v = _get(values, "Use Background Color")
    if _v is None:
        parts.append("Option to specify solid background color for button = on")
    elif _on(_v):
        parts.append("Option to specify solid background color for button = on")
    else:
        parts.append("Option to specify solid background color for button = off")
    # Opacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("Button background opacity = 1")
    else:
        parts.append("Button background opacity = " + _one(_v))
    # Corner Radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Corner Radius")
    if _v not in (None, ''):
        parts.append("Corner radius of area with button background color scalar = " + _one(_v))
    # X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "X Offset")
    if _v not in (None, ''):
        parts.append("Horizontal offset of left edge of foreground image from left edge of block scalar = " + _one(_v))
    # Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Y Offset")
    if _v not in (None, ''):
        parts.append("Vertical offset of top edge of foreground image from top edge of block scalar = " + _one(_v))
    # Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Width")
    if _v not in (None, ''):
        parts.append("Foreground image width scalar = " + _one(_v))
    # Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Height")
    if _v not in (None, ''):
        parts.append("Foreground image height scalar = " + _one(_v))

