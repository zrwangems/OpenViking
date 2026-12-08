# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Geometric Transformations/Resize.md
"""块描述：Resize（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Resize"
TITLE = "Resize"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Geometric Transformations/Resize.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Enlarge or shrink entire image or region of interest within image"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Resize block enlarges or shrinks the input image or a region of interest (ROI) within the image. The block resizes along the row dimension followed by the column dimension, or vice-versa."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "Input image or video matrix | array"),
    ("ROI", "input", "Region of interest vector"),
    ("Out", "output", "Resized output image or video matrix | array"),
    ("Flag", "output", "ROI is outside image region 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify", "Specify", "Aspects of image to resize", "value", "Output size as a percentage of input size"),
    ("Resize factor in percentage", "Resize factor in percentage", "Percentage factor for input image transformation", "value", "[200 150]"),
    ("Number of output columns", "Number of output columns", "Number of columns in output image", "value", "25"),
    ("Number of output rows", "Number of output rows", "Number of rows in output image", "value", "25"),
    ("Number of output rows and columns", "Number of output rows and columns", "Number of rows and columns in output image", "value", "[25 35]"),
    ("Interpolation method", "Interpolation method", "Interpolation method", "choice", "Bilinear"),
    ("Perform antialiasing when resize factor is between 0 and 100", "Perform antialiasing when resize factor is between 0 and 100", "Prevent aliasing when shrinking image", "toggle", "off"),
    ("Enable ROI processing", "Enable ROI processing", "Enable ROI input", "toggle", "off"),
    ("Output flag indicating if ROI is within image bounds", "Output flag indicating if ROI is within image bounds", "Enable flag indicating if specified ROI is outside input image region", "toggle", "off"),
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
    # Specify：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify")
    if _v in (None, ''):
        parts.append("Aspects of image to resize = Output size as a percentage of input size")
    else:
        parts.append("Aspects of image to resize = " + _one(_v))
    # Resize factor in percentage：要填值或数据，取实例值或占位符
    _v = _get(values, "Resize factor in percentage")
    if _v in (None, ''):
        parts.append("Percentage factor for input image transformation = [200 150]")
    else:
        parts.append("Percentage factor for input image transformation = " + _one(_v))
    # Number of output columns：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of output columns")
    if _v in (None, ''):
        parts.append("Number of columns in output image = 25")
    else:
        parts.append("Number of columns in output image = " + _one(_v))
    # Number of output rows：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of output rows")
    if _v in (None, ''):
        parts.append("Number of rows in output image = 25")
    else:
        parts.append("Number of rows in output image = " + _one(_v))
    # Number of output rows and columns：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of output rows and columns")
    if _v in (None, ''):
        parts.append("Number of rows and columns in output image = [25 35]")
    else:
        parts.append("Number of rows and columns in output image = " + _one(_v))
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
    elif _same(_v, "Lanczos2"):
        parts.append("Interpolation method = Lanczos2")
    elif _same(_v, "Lanczos3"):
        parts.append("Interpolation method = Lanczos3")
    else:
        parts.append("Interpolation method = " + _one(_v))
    # Perform antialiasing when resize factor is between 0 and 100：开关量，if/else 分支
    _v = _get(values, "Perform antialiasing when resize factor is between 0 and 100")
    if _v is None:
        parts.append("Prevent aliasing when shrinking image = off")
    elif _on(_v):
        parts.append("Prevent aliasing when shrinking image = on")
    else:
        parts.append("Prevent aliasing when shrinking image = off")
    # Enable ROI processing：开关量，if/else 分支
    _v = _get(values, "Enable ROI processing")
    if _v is None:
        parts.append("Enable ROI input = off")
    elif _on(_v):
        parts.append("Enable ROI input = on")
    else:
        parts.append("Enable ROI input = off")
    # Output flag indicating if ROI is within image bounds：开关量，if/else 分支
    _v = _get(values, "Output flag indicating if ROI is within image bounds")
    if _v is None:
        parts.append("Enable flag indicating if specified ROI is outside input image region = off")
    elif _on(_v):
        parts.append("Enable flag indicating if specified ROI is outside input image region = on")
    else:
        parts.append("Enable flag indicating if specified ROI is outside input image region = off")

