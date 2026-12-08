# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Dashboard/Push_Button.md
"""块描述：PushButtonBlock（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PushButtonBlock"
TITLE = "Push Button"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Dashboard/Push_Button.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Change parameter or variable value using button"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Push Button block to change the value of the connected variable or parameter before or during simulation."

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
    ("Connection", "Connection", "Block parameter value to connect parameter value connection options", "value", None),
    ("Button Text", "Button Text", "Text label for button", "value", "Button"),
    ("On Value", "On Value", "Value assigned to connected parameter when button is pressed or latched", "value", "1"),
    ("Button Type", "Button Type", "Button response to click", "choice", "Momentary"),
    ("Label", "Label", "Block label position", "choice", "Hide"),
    ("Opacity", "Opacity", "Block background opacity", "value", "1"),
    ("Foreground Color", "Foreground Color", "Block foreground color [r g b] vector", "value", None),
    ("Icon", "Icon", "Icon to display on button", "choice", "SVG file"),
    ("Icon Alignment", "Icon Alignment", "Icon alignment relative to button text", "choice", "Left"),
    ("Customize Icon Color", "Customize Icon Color", "Whether to use icon on and off colors", "toggle", "Off"),
    ("On Color", "On Color", "Icon color when block is pressed or latched [r g b] vector", "value", None),
    ("Off Color", "Off Color", "Icon color when block is not pressed or latched [r g b] vector", "value", None),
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
        parts.append("Block parameter value to connect parameter value connection options = " + _one(_v))
    # Button Text：要填值或数据，取实例值或占位符
    _v = _get(values, "Button Text")
    if _v in (None, ''):
        parts.append("Text label for button = Button")
    else:
        parts.append("Text label for button = " + _one(_v))
    # On Value：要填值或数据，取实例值或占位符
    _v = _get(values, "On Value")
    if _v in (None, ''):
        parts.append("Value assigned to connected parameter when button is pressed or latched = 1")
    else:
        parts.append("Value assigned to connected parameter when button is pressed or latched = " + _one(_v))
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
    # Label：选择量，按文档取值分支
    _v = _get(values, "Label")
    if _v is None:
        parts.append("Block label position = Hide")
    elif _same(_v, "Hide"):
        parts.append("Block label position = Hide")
    elif _same(_v, "Bottom"):
        parts.append("Block label position = Bottom")
    elif _same(_v, "Top"):
        parts.append("Block label position = Top")
    else:
        parts.append("Block label position = " + _one(_v))
    # Opacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("Block background opacity = 1")
    else:
        parts.append("Block background opacity = " + _one(_v))
    # Foreground Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Foreground Color")
    if _v not in (None, ''):
        parts.append("Block foreground color [r g b] vector = " + _one(_v))
    # Icon：选择量，按文档取值分支
    _v = _get(values, "Icon")
    if _v is None:
        parts.append("Icon to display on button = SVG file")
    elif _same(_v, "SVG file"):
        parts.append("Icon to display on button = SVG file")
    elif _same(_v, "PNG file"):
        parts.append("Icon to display on button = PNG file")
    elif _same(_v, "JPEG file"):
        parts.append("Icon to display on button = JPEG file")
    else:
        parts.append("Icon to display on button = " + _one(_v))
    # Icon Alignment：选择量，按文档取值分支
    _v = _get(values, "Icon Alignment")
    if _v is None:
        parts.append("Icon alignment relative to button text = Left")
    elif _same(_v, "Left"):
        parts.append("Icon alignment relative to button text = Left")
    elif _same(_v, "Right"):
        parts.append("Icon alignment relative to button text = Right")
    elif _same(_v, "Top"):
        parts.append("Icon alignment relative to button text = Top")
    elif _same(_v, "Bottom"):
        parts.append("Icon alignment relative to button text = Bottom")
    elif _same(_v, "Center"):
        parts.append("Icon alignment relative to button text = Center")
    else:
        parts.append("Icon alignment relative to button text = " + _one(_v))
    # Customize Icon Color：开关量，if/else 分支
    _v = _get(values, "Customize Icon Color")
    if _v is None:
        parts.append("Whether to use icon on and off colors = off")
    elif _on(_v):
        parts.append("Whether to use icon on and off colors = on")
    else:
        parts.append("Whether to use icon on and off colors = off")
    # On Color：要填值或数据，取实例值或占位符
    _v = _get(values, "On Color")
    if _v not in (None, ''):
        parts.append("Icon color when block is pressed or latched [r g b] vector = " + _one(_v))
    # Off Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Off Color")
    if _v not in (None, ''):
        parts.append("Icon color when block is not pressed or latched [r g b] vector = " + _one(_v))

