# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Statistics/Blob_Analysis.md
"""块描述：Blob Analysis（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Blob Analysis"
TITLE = "Blob Analysis"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Statistics/Blob_Analysis.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Statistics for labeled regions"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Blob Analysis block calculates statistics for labeled regions in a binary image. The block returns quantities such as the centroid, bounding box, label matrix, and blob count."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BW", "input", "Binary image vector | matrix"),
    ("Area", "output", "Number of pixels in labeled regions vector"),
    ("Centroid", "output", "Centroid coordinates M -by-2 matrix"),
    ("BBox", "output", "Bounding box coordinates M -by-4 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Area", "Area", "Number of pixels in labeled regions vector", "value", None),
    ("Centroid", "Centroid", "Centroid coordinates M -by-2 matrix", "value", None),
    ("BBox", "BBox", "Bounding box coordinates M -by-4 matrix", "value", None),
    ("Major axis length", "Major axis length", "Length of major axis of ellipses", "toggle", "off"),
    ("Minor axis length", "Minor axis length", "Length of minor axis of ellipses", "toggle", "off"),
    ("Orientation", "Orientation", "Orientation", "toggle", "off"),
    ("Eccentricity", "Eccentricity", "Eccentricity", "toggle", "off"),
    ("Equivalent diameter squared", "Equivalent diameter squared", "Equivalent diameter squared", "toggle", "off"),
    ("Extent", "Extent", "Extent", "toggle", "off"),
    ("Perimeter", "Perimeter", "Perimeter length", "toggle", "off"),
    ("Statistics output data type", "Statistics output data type", "Output data type", "choice", "double"),
    ("Connectivity", "Connectivity", "Number of labeled regions", "choice", "8"),
    ("Output label matrix", "Output label matrix", "Output label matrix", "toggle", "off"),
    ("Maximum number of blobs", "Maximum number of blobs", "Maximum number of blobs scalar", "value", None),
    ("Warn if maximum number of blobs is exceeded", "Warn if maximum number of blobs is exceeded", "Warn if maximum number of blobs is exceeded", "toggle", "on"),
    ("Output actual number of blobs", "Output actual number of blobs", "Number of blobs", "toggle", "off"),
    ("Specify minimum blob area in pixels", "Specify minimum blob area in pixels", "Minimum blob area in pixels", "value", "0"),
    ("Specify maximum blob area in pixels", "Specify maximum blob area in pixels", "Maximum blob area in pixels", "value", "intmax('uint32')"),
    ("Exclude blobs touching image border", "Exclude blobs touching image border", "Exclude blobs touching image border", "toggle", "off"),
    ("Output blob statistics as a variable size signal", "Output blob statistics as a variable size signal", "Output blob statistics as a variable size signal", "toggle", "off"),
    ("Fill empty spaces in output", "Fill empty spaces in output", "Fill empty spaces in output", "toggle", "off"),
    ("Fill values", "Fill values", "Scalar used to fill empty spaces in output", "value", "-1"),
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
    # Area：要填值或数据，取实例值或占位符
    _v = _get(values, "Area")
    if _v not in (None, ''):
        parts.append("Number of pixels in labeled regions vector = " + _one(_v))
    # Centroid：要填值或数据，取实例值或占位符
    _v = _get(values, "Centroid")
    if _v not in (None, ''):
        parts.append("Centroid coordinates M -by-2 matrix = " + _one(_v))
    # BBox：要填值或数据，取实例值或占位符
    _v = _get(values, "BBox")
    if _v not in (None, ''):
        parts.append("Bounding box coordinates M -by-4 matrix = " + _one(_v))
    # Major axis length：开关量，if/else 分支
    _v = _get(values, "Major axis length")
    if _v is None:
        parts.append("Length of major axis of ellipses = off")
    elif _on(_v):
        parts.append("Length of major axis of ellipses = on")
    else:
        parts.append("Length of major axis of ellipses = off")
    # Minor axis length：开关量，if/else 分支
    _v = _get(values, "Minor axis length")
    if _v is None:
        parts.append("Length of minor axis of ellipses = off")
    elif _on(_v):
        parts.append("Length of minor axis of ellipses = on")
    else:
        parts.append("Length of minor axis of ellipses = off")
    # Orientation：开关量，if/else 分支
    _v = _get(values, "Orientation")
    if _v is None:
        parts.append("Orientation = off")
    elif _on(_v):
        parts.append("Orientation = on")
    else:
        parts.append("Orientation = off")
    # Eccentricity：开关量，if/else 分支
    _v = _get(values, "Eccentricity")
    if _v is None:
        parts.append("Eccentricity = off")
    elif _on(_v):
        parts.append("Eccentricity = on")
    else:
        parts.append("Eccentricity = off")
    # Equivalent diameter squared：开关量，if/else 分支
    _v = _get(values, "Equivalent diameter squared")
    if _v is None:
        parts.append("Equivalent diameter squared = off")
    elif _on(_v):
        parts.append("Equivalent diameter squared = on")
    else:
        parts.append("Equivalent diameter squared = off")
    # Extent：开关量，if/else 分支
    _v = _get(values, "Extent")
    if _v is None:
        parts.append("Extent = off")
    elif _on(_v):
        parts.append("Extent = on")
    else:
        parts.append("Extent = off")
    # Perimeter：开关量，if/else 分支
    _v = _get(values, "Perimeter")
    if _v is None:
        parts.append("Perimeter length = off")
    elif _on(_v):
        parts.append("Perimeter length = on")
    else:
        parts.append("Perimeter length = off")
    # Statistics output data type：选择量，按文档取值分支
    _v = _get(values, "Statistics output data type")
    if _v is None:
        parts.append("Output data type = double")
    elif _same(_v, "double"):
        parts.append("Output data type = double")
    elif _same(_v, "single"):
        parts.append("Output data type = single")
    elif _same(_v, "specify via Data Types tab"):
        parts.append("Output data type = specify via Data Types tab")
    else:
        parts.append("Output data type = " + _one(_v))
    # Connectivity：选择量，按文档取值分支
    _v = _get(values, "Connectivity")
    if _v is None:
        parts.append("Number of labeled regions = 8")
    elif _same(_v, "8"):
        parts.append("Number of labeled regions = 8")
    elif _same(_v, "4"):
        parts.append("Number of labeled regions = 4")
    else:
        parts.append("Number of labeled regions = " + _one(_v))
    # Output label matrix：开关量，if/else 分支
    _v = _get(values, "Output label matrix")
    if _v is None:
        parts.append("Output label matrix = off")
    elif _on(_v):
        parts.append("Output label matrix = on")
    else:
        parts.append("Output label matrix = off")
    # Maximum number of blobs：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of blobs")
    if _v not in (None, ''):
        parts.append("Maximum number of blobs scalar = " + _one(_v))
    # Warn if maximum number of blobs is exceeded：开关量，if/else 分支
    _v = _get(values, "Warn if maximum number of blobs is exceeded")
    if _v is None:
        parts.append("Warn if maximum number of blobs is exceeded = on")
    elif _on(_v):
        parts.append("Warn if maximum number of blobs is exceeded = on")
    else:
        parts.append("Warn if maximum number of blobs is exceeded = off")
    # Output actual number of blobs：开关量，if/else 分支
    _v = _get(values, "Output actual number of blobs")
    if _v is None:
        parts.append("Number of blobs = off")
    elif _on(_v):
        parts.append("Number of blobs = on")
    else:
        parts.append("Number of blobs = off")
    # Specify minimum blob area in pixels：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify minimum blob area in pixels")
    if _v in (None, ''):
        parts.append("Minimum blob area in pixels = 0")
    else:
        parts.append("Minimum blob area in pixels = " + _one(_v))
    # Specify maximum blob area in pixels：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify maximum blob area in pixels")
    if _v in (None, ''):
        parts.append("Maximum blob area in pixels = intmax('uint32')")
    else:
        parts.append("Maximum blob area in pixels = " + _one(_v))
    # Exclude blobs touching image border：开关量，if/else 分支
    _v = _get(values, "Exclude blobs touching image border")
    if _v is None:
        parts.append("Exclude blobs touching image border = off")
    elif _on(_v):
        parts.append("Exclude blobs touching image border = on")
    else:
        parts.append("Exclude blobs touching image border = off")
    # Output blob statistics as a variable size signal：开关量，if/else 分支
    _v = _get(values, "Output blob statistics as a variable size signal")
    if _v is None:
        parts.append("Output blob statistics as a variable size signal = off")
    elif _on(_v):
        parts.append("Output blob statistics as a variable size signal = on")
    else:
        parts.append("Output blob statistics as a variable size signal = off")
    # Fill empty spaces in output：开关量，if/else 分支
    _v = _get(values, "Fill empty spaces in output")
    if _v is None:
        parts.append("Fill empty spaces in output = off")
    elif _on(_v):
        parts.append("Fill empty spaces in output = on")
    else:
        parts.append("Fill empty spaces in output = off")
    # Fill values：要填值或数据，取实例值或占位符
    _v = _get(values, "Fill values")
    if _v in (None, ''):
        parts.append("Scalar used to fill empty spaces in output = -1")
    else:
        parts.append("Scalar used to fill empty spaces in output = " + _one(_v))

