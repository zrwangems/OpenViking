# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Text & Graphics/Draw_Shapes.md
"""块描述：Draw Shapes（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Draw Shapes"
TITLE = "Draw Shapes"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Text & Graphics/Draw_Shapes.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Draw rectangles, lines, polygons, or circles on images"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Draw Shapes block draws rectangles, lines, polygons, or circles on images by overwriting the pixel values. As a result, the shapes are drawn on the output image."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "Input image or video stream M -by- N matrix of intensity values | M -by- N -by- 3 array of color values"),
    ("R", "input", "Red color channel of the image or video frame M -by- N matrix"),
    ("G", "input", "Green color channel of the image or video frame M -by- N matrix"),
    ("B", "input", "Blue color channel of the image or video frame M -by- N matrix"),
    ("Pts", "input", "Shape coordinates M -by-3 matrix | M -by-4 matrix | M -by-2 L matrix"),
    ("ROI", "input", "Region of interest 4-element vector"),
    ("Clr", "input", "Color of shape 3-element vector | M -by- 3 matrix"),
    ("Port_1", "output", "Output image M -by- N matrix of intensity values | M -by- N -by- 3 array of color values"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Shape", "Shape", "Shape to draw", "choice", "Rectangles"),
    ("Fill shapes", "Fill shapes", "Fill shapes with color", "toggle", "off"),
    ("Line width", "Line width", "Line width for the shapes", "value", "1"),
    ("Fill color source", "Fill color source", "Input source to specify fill color", "choice", "Specify via dialog"),
    ("Fill color", "Fill color", "Color to fill the shapes", "choice", "Black"),
    ("Border color source", "Border color source", "Input source to specify border color", "choice", "Specify via dialog"),
    ("Border color", "Border color", "Outline color of the shape", "choice", "Black"),
    ("Color value(s)", "Color value(s)", "Color value to draw the border or fill the shape", "value", None),
    ("Opacity factor (between 0 and 1)", "Opacity factor (between 0 and 1)", "Opacity of the color value in the range", "value", "[0,1]"),
    ("Use antialiasing", "Use antialiasing", "Smoothing algorithm", "toggle", "off"),
    ("Draw shapes in", "Draw shapes in", "Region to draw the shape", "choice", "Entire image"),
    ("Image signal", "Image signal", "Number of input ports for the image signal", "choice", "One multidimensional signal"),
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
    # Shape：选择量，按文档取值分支
    _v = _get(values, "Shape")
    if _v is None:
        parts.append("Shape to draw = Rectangles")
    elif _same(_v, "Rectangles"):
        parts.append("Shape to draw = Rectangles")
    elif _same(_v, "Lines"):
        parts.append("Shape to draw = Lines")
    elif _same(_v, "Polygons"):
        parts.append("Shape to draw = Polygons")
    elif _same(_v, "Circles"):
        parts.append("Shape to draw = Circles")
    else:
        parts.append("Shape to draw = " + _one(_v))
    # Fill shapes：开关量，if/else 分支
    _v = _get(values, "Fill shapes")
    if _v is None:
        parts.append("Fill shapes with color = off")
    elif _on(_v):
        parts.append("Fill shapes with color = on")
    else:
        parts.append("Fill shapes with color = off")
    # Line width：要填值或数据，取实例值或占位符
    _v = _get(values, "Line width")
    if _v in (None, ''):
        parts.append("Line width for the shapes = 1")
    else:
        parts.append("Line width for the shapes = " + _one(_v))
    # Fill color source：选择量，按文档取值分支
    _v = _get(values, "Fill color source")
    if _v is None:
        parts.append("Input source to specify fill color = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Input source to specify fill color = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Input source to specify fill color = Input port")
    else:
        parts.append("Input source to specify fill color = " + _one(_v))
    # Fill color：选择量，按文档取值分支
    _v = _get(values, "Fill color")
    if _v is None:
        parts.append("Color to fill the shapes = Black")
    elif _same(_v, "Black"):
        parts.append("Color to fill the shapes = Black")
    elif _same(_v, "White"):
        parts.append("Color to fill the shapes = White")
    elif _same(_v, "User-specified value"):
        parts.append("Color to fill the shapes = User-specified value")
    else:
        parts.append("Color to fill the shapes = " + _one(_v))
    # Border color source：选择量，按文档取值分支
    _v = _get(values, "Border color source")
    if _v is None:
        parts.append("Input source to specify border color = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Input source to specify border color = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Input source to specify border color = Input port")
    else:
        parts.append("Input source to specify border color = " + _one(_v))
    # Border color：选择量，按文档取值分支
    _v = _get(values, "Border color")
    if _v is None:
        parts.append("Outline color of the shape = Black")
    elif _same(_v, "Black"):
        parts.append("Outline color of the shape = Black")
    elif _same(_v, "White"):
        parts.append("Outline color of the shape = White")
    elif _same(_v, "User-specified value"):
        parts.append("Outline color of the shape = User-specified value")
    else:
        parts.append("Outline color of the shape = " + _one(_v))
    # Color value(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Color value(s)")
    if _v not in (None, ''):
        parts.append("Color value to draw the border or fill the shape = " + _one(_v))
    # Opacity factor (between 0 and 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity factor (between 0 and 1)")
    if _v in (None, ''):
        parts.append("Opacity of the color value in the range = [0,1]")
    else:
        parts.append("Opacity of the color value in the range = " + _one(_v))
    # Use antialiasing：开关量，if/else 分支
    _v = _get(values, "Use antialiasing")
    if _v is None:
        parts.append("Smoothing algorithm = off")
    elif _on(_v):
        parts.append("Smoothing algorithm = on")
    else:
        parts.append("Smoothing algorithm = off")
    # Draw shapes in：选择量，按文档取值分支
    _v = _get(values, "Draw shapes in")
    if _v is None:
        parts.append("Region to draw the shape = Entire image")
    elif _same(_v, "Entire image"):
        parts.append("Region to draw the shape = Entire image")
    elif _same(_v, "Specify region of interest via port"):
        parts.append("Region to draw the shape = Specify region of interest via port")
    else:
        parts.append("Region to draw the shape = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("Number of input ports for the image signal = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("Number of input ports for the image signal = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("Number of input ports for the image signal = Separate color signals")
    else:
        parts.append("Number of input ports for the image signal = " + _one(_v))

