# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Geometric Transformations/Rotate.md
"""块描述：Rotate（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Rotate"
TITLE = "Rotate"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Geometric Transformations/Rotate.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Rotate image by specified angle"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Rotate block to rotate a grayscale or color image by an angle specified in radians."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "Image to rotate matrix | array"),
    ("Angle", "input", "Rotation angle scalar"),
    ("Output", "output", "Rotated image matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output size", "Output size", "Size of rotated image", "choice", "Expanded to fit rotated input image"),
    ("Rotation angle source", "Rotation angle source", "Rotation angle source", "choice", "Specify via dialog"),
    ("Angle (radians)", "Angle (radians)", "Rotation angle", "value", "pi/6"),
    ("Maximum angle (enter pi radians to accommodate all positive and negative angles)", "Maximum angle (enter pi radians to accommodate all positive and negative angles)", "Maximum angle of rotation", "value", "pi"),
    ("Display rotated image in", "Display rotated image in", "Position of output image", "choice", "Top-left corner"),
    ("Sine value computation method", "Sine value computation method", "Sine value computation method", "choice", "Table lookup"),
    ("Background fill value", "Background fill value", "Background fill value numeric", "value", None),
    ("Interpolation method", "Interpolation method", "Interpolation method", "choice", "Bilinear"),
    ("Angle values", "Angle values", "Fixed-point parameter for angle values", "choice", "Same word length as input"),
    ("Lock data type settings against change by the fixed-point tools", "Lock data type settings against change by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Output size：选择量，按文档取值分支
    _v = _get(values, "Output size")
    if _v is None:
        parts.append("Size of rotated image = Expanded to fit rotated input image")
    elif _same(_v, "Expanded to fit rotated input image"):
        parts.append("Size of rotated image = Expanded to fit rotated input image")
    elif _same(_v, "Same as input image"):
        parts.append("Size of rotated image = Same as input image")
    else:
        parts.append("Size of rotated image = " + _one(_v))
    # Rotation angle source：选择量，按文档取值分支
    _v = _get(values, "Rotation angle source")
    if _v is None:
        parts.append("Rotation angle source = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Rotation angle source = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Rotation angle source = Input port")
    else:
        parts.append("Rotation angle source = " + _one(_v))
    # Angle (radians)：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle (radians)")
    if _v in (None, ''):
        parts.append("Rotation angle = pi/6")
    else:
        parts.append("Rotation angle = " + _one(_v))
    # Maximum angle (enter pi radians to accommodate all positive and negative angles)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum angle (enter pi radians to accommodate all positive and negative angles)")
    if _v in (None, ''):
        parts.append("Maximum angle of rotation = pi")
    else:
        parts.append("Maximum angle of rotation = " + _one(_v))
    # Display rotated image in：选择量，按文档取值分支
    _v = _get(values, "Display rotated image in")
    if _v is None:
        parts.append("Position of output image = Top-left corner")
    elif _same(_v, "Top-left corner"):
        parts.append("Position of output image = Top-left corner")
    elif _same(_v, "Center"):
        parts.append("Position of output image = Center")
    else:
        parts.append("Position of output image = " + _one(_v))
    # Sine value computation method：选择量，按文档取值分支
    _v = _get(values, "Sine value computation method")
    if _v is None:
        parts.append("Sine value computation method = Table lookup")
    elif _same(_v, "Table lookup"):
        parts.append("Sine value computation method = Table lookup")
    elif _same(_v, "Trigonometric function"):
        parts.append("Sine value computation method = Trigonometric function")
    else:
        parts.append("Sine value computation method = " + _one(_v))
    # Background fill value：要填值或数据，取实例值或占位符
    _v = _get(values, "Background fill value")
    if _v not in (None, ''):
        parts.append("Background fill value numeric = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Interpolation method = Bilinear")
    elif _same(_v, "Bilinear"):
        parts.append("Interpolation method = Bilinear")
    elif _same(_v, "Nearest neighbor"):
        parts.append("Interpolation method = Nearest neighbor")
    elif _same(_v, "Bicubic"):
        parts.append("Interpolation method = Bicubic")
    else:
        parts.append("Interpolation method = " + _one(_v))
    # Angle values：选择量，按文档取值分支
    _v = _get(values, "Angle values")
    if _v is None:
        parts.append("Fixed-point parameter for angle values = Same word length as input")
    elif _same(_v, "Same word length as input"):
        parts.append("Fixed-point parameter for angle values = Same word length as input")
    elif _same(_v, "Specify word length"):
        parts.append("Fixed-point parameter for angle values = Specify word length")
    elif _same(_v, "Binary point scaling"):
        parts.append("Fixed-point parameter for angle values = Binary point scaling")
    else:
        parts.append("Fixed-point parameter for angle values = " + _one(_v))
    # Lock data type settings against change by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against change by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

