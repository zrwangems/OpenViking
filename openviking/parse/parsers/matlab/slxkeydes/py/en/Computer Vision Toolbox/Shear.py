# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Geometric Transformations/Shear.md
"""块描述：Shear（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Shear"
TITLE = "Shear"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Geometric Transformations/Shear.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Shift rows or columns of an image or a video frame by linearly varying offset"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Shear block transforms an input image or a video frame by shifting the rows or columns. The block transforms the input image using either horizontal or vertical shear."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "Input image or video matrix | array"),
    ("S", "input", "Shear value vector"),
    ("Output", "output", "Transformed image or video matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Shear direction", "Shear direction", "Direction of transformation", "choice", "Horizontal"),
    ("Output size after shear", "Output size after shear", "Transformed image size", "choice", "Full"),
    ("Shear values source", "Shear values source", "Source of shear value offset limits", "choice", "Specify via dialog"),
    ("Row/column shear values [first last]", "Row/column shear values [first last]", "Shear value offset limits", "value", "[0 3]"),
    ("Maximum shear value", "Maximum shear value", "Maximum row or column shear", "value", "20"),
    ("Background fill value", "Background fill value", "Intensity value of the background in transformed image", "value", "0"),
    ("Interpolation method", "Interpolation method", "Method for interpolating transformed pixel values", "choice", "Bilinear"),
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
    # Shear direction：选择量，按文档取值分支
    _v = _get(values, "Shear direction")
    if _v is None:
        parts.append("Direction of transformation = Horizontal")
    elif _same(_v, "Horizontal"):
        parts.append("Direction of transformation = Horizontal")
    elif _same(_v, "Vertical"):
        parts.append("Direction of transformation = Vertical")
    else:
        parts.append("Direction of transformation = " + _one(_v))
    # Output size after shear：选择量，按文档取值分支
    _v = _get(values, "Output size after shear")
    if _v is None:
        parts.append("Transformed image size = Full")
    elif _same(_v, "Full"):
        parts.append("Transformed image size = Full")
    elif _same(_v, "Same as input image"):
        parts.append("Transformed image size = Same as input image")
    else:
        parts.append("Transformed image size = " + _one(_v))
    # Shear values source：选择量，按文档取值分支
    _v = _get(values, "Shear values source")
    if _v is None:
        parts.append("Source of shear value offset limits = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of shear value offset limits = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of shear value offset limits = Input port")
    else:
        parts.append("Source of shear value offset limits = " + _one(_v))
    # Row/column shear values [first last]：要填值或数据，取实例值或占位符
    _v = _get(values, "Row/column shear values [first last]")
    if _v in (None, ''):
        parts.append("Shear value offset limits = [0 3]")
    else:
        parts.append("Shear value offset limits = " + _one(_v))
    # Maximum shear value：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum shear value")
    if _v in (None, ''):
        parts.append("Maximum row or column shear = 20")
    else:
        parts.append("Maximum row or column shear = " + _one(_v))
    # Background fill value：要填值或数据，取实例值或占位符
    _v = _get(values, "Background fill value")
    if _v in (None, ''):
        parts.append("Intensity value of the background in transformed image = 0")
    else:
        parts.append("Intensity value of the background in transformed image = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Method for interpolating transformed pixel values = Bilinear")
    elif _same(_v, "Bilinear"):
        parts.append("Method for interpolating transformed pixel values = Bilinear")
    elif _same(_v, "Nearest neighbor"):
        parts.append("Method for interpolating transformed pixel values = Nearest neighbor")
    elif _same(_v, "Bicubic"):
        parts.append("Method for interpolating transformed pixel values = Bicubic")
    else:
        parts.append("Method for interpolating transformed pixel values = " + _one(_v))

