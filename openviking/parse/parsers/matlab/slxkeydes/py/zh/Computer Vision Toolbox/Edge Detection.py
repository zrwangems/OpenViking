# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Analysis & Enhancement/Edge_Detection.md
"""块描述：Edge Detection（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Edge Detection"
TITLE = "Edge Detection"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Analysis & Enhancement/Edge_Detection.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 Sobel、Prewitt、Roberts 或 Canny 方法查找图像中对象的边缘"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Edge Detection 模块查找输入图像中对象的边缘。该模块支持四种方法：Sobel、Prewitt、Roberts 和 Canny。前三种方法通过近似图像的梯度幅值来查找边缘。该模块分别使用 Sobel、Prewitt 或 Roberts 核卷积输入矩阵，并输出所得的图像梯度分量。此外，该模块通过对梯度幅值进行阈值处理，输出边缘检测的二值图像。 Canny 方法使用高斯滤波器的导数计算输入图像的梯度。然后通过寻找梯度的局部最大值来查找边缘。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I", "input", "输入图像 matrix"),
    ("Th", "input", "阈值 scalar | vector"),
    ("Edge", "output", "边缘检测结果 matrix"),
    ("Gv", "output", "对垂直边缘的梯度响应 matrix"),
    ("Gh", "output", "对水平边缘的梯度响应 matrix"),
    ("G45", "output", "对 45 度边缘的梯度响应 matrix"),
    ("G135", "output", "对 135 度边缘的梯度响应 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "边缘检测方法", "choice", "Sobel"),
    ("Output Type", "Output Type", "输出图像类型", "choice", "Binary image"),
    ("User-defined threshold", "User-defined threshold", "User-defined threshold", "toggle", "off"),
    ("Threshold source", "Threshold source", "Threshold source", "choice", "Input port"),
    ("Threshold", "Threshold", "阈值", "value", "20"),
    ("Threshold, [Low High]", "Threshold, [Low High]", "Canny 边缘检测的阈值", "value", "[0.25 0.60]"),
    ("Threshold scale factor:(used to automatically calculate threshold value)", "Threshold scale factor:(used to automatically calculate threshold value)", "阈值缩放因子", "value", "4"),
    ("Edge Thinning", "Edge Thinning", "边缘细化", "toggle", "off"),
    ("Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)", "Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)", "弱边缘和非边缘像素的近似百分比", "value", "70"),
    ("Standard deviation of Gaussian filter", "Standard deviation of Gaussian filter", "高斯滤波器的标准差", "value", "Gaussian filter 1"),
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
        parts.append("边缘检测方法 = Sobel")
    elif _same(_v, "Sobel"):
        parts.append("边缘检测方法 = Sobel")
    elif _same(_v, "Prewitt"):
        parts.append("边缘检测方法 = Prewitt")
    elif _same(_v, "Roberts"):
        parts.append("边缘检测方法 = Roberts")
    elif _same(_v, "Canny"):
        parts.append("边缘检测方法 = Canny")
    else:
        parts.append("边缘检测方法 = " + _one(_v))
    # Output Type：选择量，按文档取值分支
    _v = _get(values, "Output Type")
    if _v is None:
        parts.append("输出图像类型 = Binary image")
    elif _same(_v, "Binary image"):
        parts.append("输出图像类型 = Binary image")
    elif _same(_v, "Gradient components"):
        parts.append("输出图像类型 = Gradient components")
    elif _same(_v, "Binary image and gradient components"):
        parts.append("输出图像类型 = Binary image and gradient components")
    else:
        parts.append("输出图像类型 = " + _one(_v))
    # User-defined threshold：开关量，if/else 分支
    _v = _get(values, "User-defined threshold")
    if _v is None:
        parts.append("User-defined threshold = 关")
    elif _on(_v):
        parts.append("User-defined threshold = 开")
    else:
        parts.append("User-defined threshold = 关")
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
        parts.append("阈值 = 20")
    else:
        parts.append("阈值 = " + _one(_v))
    # Threshold, [Low High]：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold, [Low High]")
    if _v in (None, ''):
        parts.append("Canny 边缘检测的阈值 = [0.25 0.60]")
    else:
        parts.append("Canny 边缘检测的阈值 = " + _one(_v))
    # Threshold scale factor:(used to automatically calculate threshold value)：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold scale factor:(used to automatically calculate threshold value)")
    if _v in (None, ''):
        parts.append("阈值缩放因子 = 4")
    else:
        parts.append("阈值缩放因子 = " + _one(_v))
    # Edge Thinning：开关量，if/else 分支
    _v = _get(values, "Edge Thinning")
    if _v is None:
        parts.append("边缘细化 = 关")
    elif _on(_v):
        parts.append("边缘细化 = 开")
    else:
        parts.append("边缘细化 = 关")
    # Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)：要填值或数据，取实例值或占位符
    _v = _get(values, "Approximate percentage of weak edge and nonedge pixels (used to automatically calculate threshold values)")
    if _v in (None, ''):
        parts.append("弱边缘和非边缘像素的近似百分比 = 70")
    else:
        parts.append("弱边缘和非边缘像素的近似百分比 = " + _one(_v))
    # Standard deviation of Gaussian filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Standard deviation of Gaussian filter")
    if _v in (None, ''):
        parts.append("高斯滤波器的标准差 = 1")
    else:
        parts.append("高斯滤波器的标准差 = " + _one(_v))

