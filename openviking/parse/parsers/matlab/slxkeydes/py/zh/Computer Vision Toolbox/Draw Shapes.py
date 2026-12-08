# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Text & Graphics/Draw_Shapes.md
"""块描述：Draw Shapes（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Draw Shapes"
TITLE = "Draw Shapes"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Text & Graphics/Draw_Shapes.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在图像上绘制矩形、线、多边形或圆"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Draw Shapes 模块通过覆盖像素值在图像上绘制矩形、线、多边形或圆。因此，形状会绘制在输出图像上。该模块使用 Bresenham 画线算法绘制线、多边形和矩形，并使用 Bresenham 画圆算法绘制圆。输出信号的大小和数据类型与馈送到 Image、R、G 和 B 端口的输入信号相同。 您可以通过输入端口设置形状填充色或边框颜色，也可以使用参数手动输入这些值。使用颜色参数指定矩形、线、多边形或圆的外观。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "输入图像或视频流 M -by- N matrix of intensity values | M -by- N -by- 3 array of color values"),
    ("R", "input", "图像或视频帧的红色通道 M -by- N matrix"),
    ("G", "input", "图像或视频帧的绿色通道 M -by- N matrix"),
    ("B", "input", "图像或视频帧的蓝色通道 M -by- N matrix"),
    ("Pts", "input", "形状坐标 M -by-3 matrix | M -by-4 matrix | M -by-2 L matrix"),
    ("ROI", "input", "感兴趣区域 4-element vector"),
    ("Clr", "input", "形状颜色 3-element vector | M -by- 3 matrix"),
    ("Port_1", "output", "输出图像 M -by- N matrix of intensity values | M -by- N -by- 3 array of color values"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Shape", "Shape", "要绘制的形状", "choice", "Rectangles"),
    ("Fill shapes", "Fill shapes", "用颜色填充形状", "toggle", "off"),
    ("Line width", "Line width", "形状的线宽", "value", "1"),
    ("Fill color source", "Fill color source", "用于指定填充色的输入源", "choice", "Specify via dialog"),
    ("Fill color", "Fill color", "用于填充形状的颜色", "choice", "Black"),
    ("Border color source", "Border color source", "用于指定边框颜色的输入源", "choice", "Specify via dialog"),
    ("Border color", "Border color", "形状的轮廓颜色", "choice", "Black"),
    ("Color value(s)", "Color value(s)", "用于绘制边框或填充形状的颜色值", "value", None),
    ("Opacity factor (between 0 and 1)", "Opacity factor (between 0 and 1)", "颜色的不透明度 value in the range", "value", "[0,1]"),
    ("Use antialiasing", "Use antialiasing", "平滑算法", "toggle", "off"),
    ("Draw shapes in", "Draw shapes in", "绘制形状的区域", "choice", "Entire image"),
    ("Image signal", "Image signal", "图像信号的输入端口数", "choice", "One multidimensional signal"),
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
        parts.append("要绘制的形状 = Rectangles")
    elif _same(_v, "Rectangles"):
        parts.append("要绘制的形状 = Rectangles")
    elif _same(_v, "Lines"):
        parts.append("要绘制的形状 = Lines")
    elif _same(_v, "Polygons"):
        parts.append("要绘制的形状 = Polygons")
    elif _same(_v, "Circles"):
        parts.append("要绘制的形状 = Circles")
    else:
        parts.append("要绘制的形状 = " + _one(_v))
    # Fill shapes：开关量，if/else 分支
    _v = _get(values, "Fill shapes")
    if _v is None:
        parts.append("用颜色填充形状 = 关")
    elif _on(_v):
        parts.append("用颜色填充形状 = 开")
    else:
        parts.append("用颜色填充形状 = 关")
    # Line width：要填值或数据，取实例值或占位符
    _v = _get(values, "Line width")
    if _v in (None, ''):
        parts.append("形状的线宽 = 1")
    else:
        parts.append("形状的线宽 = " + _one(_v))
    # Fill color source：选择量，按文档取值分支
    _v = _get(values, "Fill color source")
    if _v is None:
        parts.append("用于指定填充色的输入源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("用于指定填充色的输入源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("用于指定填充色的输入源 = Input port")
    else:
        parts.append("用于指定填充色的输入源 = " + _one(_v))
    # Fill color：选择量，按文档取值分支
    _v = _get(values, "Fill color")
    if _v is None:
        parts.append("用于填充形状的颜色 = Black")
    elif _same(_v, "Black"):
        parts.append("用于填充形状的颜色 = Black")
    elif _same(_v, "White"):
        parts.append("用于填充形状的颜色 = White")
    elif _same(_v, "User-specified value"):
        parts.append("用于填充形状的颜色 = User-specified value")
    else:
        parts.append("用于填充形状的颜色 = " + _one(_v))
    # Border color source：选择量，按文档取值分支
    _v = _get(values, "Border color source")
    if _v is None:
        parts.append("用于指定边框颜色的输入源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("用于指定边框颜色的输入源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("用于指定边框颜色的输入源 = Input port")
    else:
        parts.append("用于指定边框颜色的输入源 = " + _one(_v))
    # Border color：选择量，按文档取值分支
    _v = _get(values, "Border color")
    if _v is None:
        parts.append("形状的轮廓颜色 = Black")
    elif _same(_v, "Black"):
        parts.append("形状的轮廓颜色 = Black")
    elif _same(_v, "White"):
        parts.append("形状的轮廓颜色 = White")
    elif _same(_v, "User-specified value"):
        parts.append("形状的轮廓颜色 = User-specified value")
    else:
        parts.append("形状的轮廓颜色 = " + _one(_v))
    # Color value(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Color value(s)")
    if _v not in (None, ''):
        parts.append("用于绘制边框或填充形状的颜色值 = " + _one(_v))
    # Opacity factor (between 0 and 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity factor (between 0 and 1)")
    if _v in (None, ''):
        parts.append("颜色的不透明度 value in the range = [0,1]")
    else:
        parts.append("颜色的不透明度 value in the range = " + _one(_v))
    # Use antialiasing：开关量，if/else 分支
    _v = _get(values, "Use antialiasing")
    if _v is None:
        parts.append("平滑算法 = 关")
    elif _on(_v):
        parts.append("平滑算法 = 开")
    else:
        parts.append("平滑算法 = 关")
    # Draw shapes in：选择量，按文档取值分支
    _v = _get(values, "Draw shapes in")
    if _v is None:
        parts.append("绘制形状的区域 = Entire image")
    elif _same(_v, "Entire image"):
        parts.append("绘制形状的区域 = Entire image")
    elif _same(_v, "Specify region of interest via port"):
        parts.append("绘制形状的区域 = Specify region of interest via port")
    else:
        parts.append("绘制形状的区域 = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("图像信号的输入端口数 = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("图像信号的输入端口数 = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("图像信号的输入端口数 = Separate color signals")
    else:
        parts.append("图像信号的输入端口数 = " + _one(_v))

