# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Analysis & Enhancement/Edge_Detection.md
"""块描述：Edge Detection（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Edge Detection"
TITLE = "Edge Detection"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Analysis & Enhancement/Edge_Detection.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Find edges of objects in images using Sobel, Prewitt, Roberts, or Canny method"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Edge Detection block finds edges of objects in an input image. The block supports four methods: Sobel, Prewitt, Roberts, and Canny. The first three methods find the edges by approximating the gradient magnitude of the image."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I", "input", "Input image matrix"),
    ("Th", "input", "Threshold scalar | vector"),
    ("Edge", "output", "Edge detections matrix"),
    ("Gv", "output", "Gradient responses to vertical edges matrix"),
    ("Gh", "output", "Gradient responses to horizontal edges matrix"),
    ("G45", "output", "Gradient responses to edges at 45 degrees matrix"),
    ("G135", "output", "Gradient responses to edges at 135 degrees matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "Edge detection method", "choice", "Sobel"),
    ("Output Type", "Output Type", "Output image type", "choice", "Binary image"),
    ("User-defined threshold", "User-defined threshold", "User-defined threshold", "toggle", "off"),
    ("Threshold source", "Threshold source", "Threshold source", "choice", "Input port"),
    ("Threshold", "Threshold", "Threshold", "value", "20"),
    ("Threshold, [Low High]", "Threshold, [Low High]", "Threshold for Canny edge detection", "value", "[0.25 0.60]"),
    ("Threshold scale factor:(used to automatically calculate threshold value)", "Threshold scale factor:(used to automatically calculate threshold value)", "Threshold scale factor", "value", "4"),
    ("Edge Thinning", "Edge Thinning", "Edge thinning", "toggle", "off"),
    ("Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)", "Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)", "Approximate percentage of weak edge and nonedge pixels", "value", "70"),
    ("Standard deviation of Gaussian filter", "Standard deviation of Gaussian filter", "Standard deviation of", "value", "Gaussian filter 1"),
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
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("Edge detection method = Sobel")
    elif _same(_v, "Sobel"):
        parts.append("Edge detection method = Sobel")
    elif _same(_v, "Prewitt"):
        parts.append("Edge detection method = Prewitt")
    elif _same(_v, "Roberts"):
        parts.append("Edge detection method = Roberts")
    elif _same(_v, "Canny"):
        parts.append("Edge detection method = Canny")
    else:
        parts.append("Edge detection method = " + _one(_v))
    # Output Type：选择量，按文档取值分支
    _v = _get(values, "Output Type")
    if _v is None:
        parts.append("Output image type = Binary image")
    elif _same(_v, "Binary image"):
        parts.append("Output image type = Binary image")
    elif _same(_v, "Gradient components"):
        parts.append("Output image type = Gradient components")
    elif _same(_v, "Binary image and gradient components"):
        parts.append("Output image type = Binary image and gradient components")
    else:
        parts.append("Output image type = " + _one(_v))
    # User-defined threshold：开关量，if/else 分支
    _v = _get(values, "User-defined threshold")
    if _v is None:
        parts.append("User-defined threshold = off")
    elif _on(_v):
        parts.append("User-defined threshold = on")
    else:
        parts.append("User-defined threshold = off")
    # Threshold source：选择量，按文档取值分支
    _v = _get(values, "Threshold source")
    if _v is None:
        parts.append("Threshold source = Input port")
    elif _same(_v, "Input port"):
        parts.append("Threshold source = Input port")
    elif _same(_v, "Specify via dialog"):
        parts.append("Threshold source = Specify via dialog")
    else:
        parts.append("Threshold source = " + _one(_v))
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("Threshold = 20")
    else:
        parts.append("Threshold = " + _one(_v))
    # Threshold, [Low High]：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold, [Low High]")
    if _v in (None, ''):
        parts.append("Threshold for Canny edge detection = [0.25 0.60]")
    else:
        parts.append("Threshold for Canny edge detection = " + _one(_v))
    # Threshold scale factor:(used to automatically calculate threshold value)：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold scale factor:(used to automatically calculate threshold value)")
    if _v in (None, ''):
        parts.append("Threshold scale factor = 4")
    else:
        parts.append("Threshold scale factor = " + _one(_v))
    # Edge Thinning：开关量，if/else 分支
    _v = _get(values, "Edge Thinning")
    if _v is None:
        parts.append("Edge thinning = off")
    elif _on(_v):
        parts.append("Edge thinning = on")
    else:
        parts.append("Edge thinning = off")
    # Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)：要填值或数据，取实例值或占位符
    _v = _get(values, "Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)")
    if _v in (None, ''):
        parts.append("Approximate percentage of weak edge and nonedge pixels = 70")
    else:
        parts.append("Approximate percentage of weak edge and nonedge pixels = " + _one(_v))
    # Standard deviation of Gaussian filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Standard deviation of Gaussian filter")
    if _v in (None, ''):
        parts.append("Standard deviation of = Gaussian filter 1")
    else:
        parts.append("Standard deviation of = " + _one(_v))

