# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Statistics/Blob_Analysis.md
"""块描述：Blob Analysis（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Blob Analysis"
TITLE = "Blob Analysis"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Statistics/Blob_Analysis.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "标记区域的统计量"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Blob Analysis 模块计算二值图像中标记区域的统计量。该模块返回质心、边界框、标签矩阵和斑点计数等量。Blob Analysis 模块支持输入和输出可变大小信号。您还可以使用 Simulink® 中的 Selector (Simulink) 模块，根据统计量选择特定斑点。 有关像素和空间坐标系定义的信息，请参阅 Image Coordinate Systems 和 Coordinate Systems。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BW", "input", "二值图像 vector | matrix"),
    ("Area", "output", "标记区域中的像素数 vector"),
    ("Centroid", "output", "质心坐标 M -by-2 matrix"),
    ("BBox", "output", "边界框坐标 M -by-4 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Area", "Area", "标记区域中的像素数 vector", "value", None),
    ("Centroid", "Centroid", "质心坐标 M -by-2 matrix", "value", None),
    ("BBox", "BBox", "边界框坐标 M -by-4 matrix", "value", None),
    ("Major axis length", "Major axis length", "椭圆的长轴长度", "toggle", "off"),
    ("Minor axis length", "Minor axis length", "椭圆的短轴长度", "toggle", "off"),
    ("Orientation", "Orientation", "方向", "toggle", "off"),
    ("Eccentricity", "Eccentricity", "离心率", "toggle", "off"),
    ("Equivalent diameter squared", "Equivalent diameter squared", "等效直径的平方", "toggle", "off"),
    ("Extent", "Extent", "范围", "toggle", "off"),
    ("Perimeter", "Perimeter", "周长", "toggle", "off"),
    ("Statistics output data type", "Statistics output data type", "输出数据类型", "choice", "double"),
    ("Connectivity", "Connectivity", "标记区域的数量", "choice", "8"),
    ("Output label matrix", "Output label matrix", "输出标签矩阵", "toggle", "off"),
    ("Maximum number of blobs", "Maximum number of blobs", "斑点最大数量 scalar", "value", None),
    ("Warn if maximum number of blobs is exceeded", "Warn if maximum number of blobs is exceeded", "超过最大斑点数量时发出警告", "toggle", "on"),
    ("Output actual number of blobs", "Output actual number of blobs", "斑点数量", "toggle", "off"),
    ("Specify minimum blob area in pixels", "Specify minimum blob area in pixels", "斑点最小面积（像素）", "value", "0"),
    ("Specify maximum blob area in pixels", "Specify maximum blob area in pixels", "斑点最大面积（像素）", "value", "intmax('uint32')"),
    ("Exclude blobs touching image border", "Exclude blobs touching image border", "排除接触图像边界的斑点", "toggle", "off"),
    ("Output blob statistics as a variable size signal", "Output blob statistics as a variable size signal", "将斑点统计量输出为可变大小信号", "toggle", "off"),
    ("Fill empty spaces in output", "Fill empty spaces in output", "填充输出中的空位", "toggle", "off"),
    ("Fill values", "Fill values", "用于填充输出中空位的标量", "value", "-1"),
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
        parts.append("标记区域中的像素数 vector = " + _one(_v))
    # Centroid：要填值或数据，取实例值或占位符
    _v = _get(values, "Centroid")
    if _v not in (None, ''):
        parts.append("质心坐标 M -by-2 matrix = " + _one(_v))
    # BBox：要填值或数据，取实例值或占位符
    _v = _get(values, "BBox")
    if _v not in (None, ''):
        parts.append("边界框坐标 M -by-4 matrix = " + _one(_v))
    # Major axis length：开关量，if/else 分支
    _v = _get(values, "Major axis length")
    if _v is None:
        parts.append("椭圆的长轴长度 = 关")
    elif _on(_v):
        parts.append("椭圆的长轴长度 = 开")
    else:
        parts.append("椭圆的长轴长度 = 关")
    # Minor axis length：开关量，if/else 分支
    _v = _get(values, "Minor axis length")
    if _v is None:
        parts.append("椭圆的短轴长度 = 关")
    elif _on(_v):
        parts.append("椭圆的短轴长度 = 开")
    else:
        parts.append("椭圆的短轴长度 = 关")
    # Orientation：开关量，if/else 分支
    _v = _get(values, "Orientation")
    if _v is None:
        parts.append("方向 = 关")
    elif _on(_v):
        parts.append("方向 = 开")
    else:
        parts.append("方向 = 关")
    # Eccentricity：开关量，if/else 分支
    _v = _get(values, "Eccentricity")
    if _v is None:
        parts.append("离心率 = 关")
    elif _on(_v):
        parts.append("离心率 = 开")
    else:
        parts.append("离心率 = 关")
    # Equivalent diameter squared：开关量，if/else 分支
    _v = _get(values, "Equivalent diameter squared")
    if _v is None:
        parts.append("等效直径的平方 = 关")
    elif _on(_v):
        parts.append("等效直径的平方 = 开")
    else:
        parts.append("等效直径的平方 = 关")
    # Extent：开关量，if/else 分支
    _v = _get(values, "Extent")
    if _v is None:
        parts.append("范围 = 关")
    elif _on(_v):
        parts.append("范围 = 开")
    else:
        parts.append("范围 = 关")
    # Perimeter：开关量，if/else 分支
    _v = _get(values, "Perimeter")
    if _v is None:
        parts.append("周长 = 关")
    elif _on(_v):
        parts.append("周长 = 开")
    else:
        parts.append("周长 = 关")
    # Statistics output data type：选择量，按文档取值分支
    _v = _get(values, "Statistics output data type")
    if _v is None:
        parts.append("输出数据类型 = double")
    elif _same(_v, "double"):
        parts.append("输出数据类型 = double")
    elif _same(_v, "single"):
        parts.append("输出数据类型 = single")
    elif _same(_v, "specify via Data Types tab"):
        parts.append("输出数据类型 = specify via Data Types tab")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Connectivity：选择量，按文档取值分支
    _v = _get(values, "Connectivity")
    if _v is None:
        parts.append("标记区域的数量 = 8")
    elif _same(_v, "8"):
        parts.append("标记区域的数量 = 8")
    elif _same(_v, "4"):
        parts.append("标记区域的数量 = 4")
    else:
        parts.append("标记区域的数量 = " + _one(_v))
    # Output label matrix：开关量，if/else 分支
    _v = _get(values, "Output label matrix")
    if _v is None:
        parts.append("输出标签矩阵 = 关")
    elif _on(_v):
        parts.append("输出标签矩阵 = 开")
    else:
        parts.append("输出标签矩阵 = 关")
    # Maximum number of blobs：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of blobs")
    if _v not in (None, ''):
        parts.append("斑点最大数量 scalar = " + _one(_v))
    # Warn if maximum number of blobs is exceeded：开关量，if/else 分支
    _v = _get(values, "Warn if maximum number of blobs is exceeded")
    if _v is None:
        parts.append("超过最大斑点数量时发出警告 = 开")
    elif _on(_v):
        parts.append("超过最大斑点数量时发出警告 = 开")
    else:
        parts.append("超过最大斑点数量时发出警告 = 关")
    # Output actual number of blobs：开关量，if/else 分支
    _v = _get(values, "Output actual number of blobs")
    if _v is None:
        parts.append("斑点数量 = 关")
    elif _on(_v):
        parts.append("斑点数量 = 开")
    else:
        parts.append("斑点数量 = 关")
    # Specify minimum blob area in pixels：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify minimum blob area in pixels")
    if _v in (None, ''):
        parts.append("斑点最小面积（像素） = 0")
    else:
        parts.append("斑点最小面积（像素） = " + _one(_v))
    # Specify maximum blob area in pixels：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify maximum blob area in pixels")
    if _v in (None, ''):
        parts.append("斑点最大面积（像素） = intmax('uint32')")
    else:
        parts.append("斑点最大面积（像素） = " + _one(_v))
    # Exclude blobs touching image border：开关量，if/else 分支
    _v = _get(values, "Exclude blobs touching image border")
    if _v is None:
        parts.append("排除接触图像边界的斑点 = 关")
    elif _on(_v):
        parts.append("排除接触图像边界的斑点 = 开")
    else:
        parts.append("排除接触图像边界的斑点 = 关")
    # Output blob statistics as a variable size signal：开关量，if/else 分支
    _v = _get(values, "Output blob statistics as a variable size signal")
    if _v is None:
        parts.append("将斑点统计量输出为可变大小信号 = 关")
    elif _on(_v):
        parts.append("将斑点统计量输出为可变大小信号 = 开")
    else:
        parts.append("将斑点统计量输出为可变大小信号 = 关")
    # Fill empty spaces in output：开关量，if/else 分支
    _v = _get(values, "Fill empty spaces in output")
    if _v is None:
        parts.append("填充输出中的空位 = 关")
    elif _on(_v):
        parts.append("填充输出中的空位 = 开")
    else:
        parts.append("填充输出中的空位 = 关")
    # Fill values：要填值或数据，取实例值或占位符
    _v = _get(values, "Fill values")
    if _v in (None, ''):
        parts.append("用于填充输出中空位的标量 = -1")
    else:
        parts.append("用于填充输出中空位的标量 = " + _one(_v))

