# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vision HDL Toolbox/Analysis & Enhancement/Edge_Detector.md
"""块描述：Edge Detector（Vision HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Edge Detector"
TITLE = "Edge Detector"
TOOLBOX = "Vision HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vision HDL Toolbox/Analysis & Enhancement/Edge_Detector.md",
    "DSP System Toolbox/Signal Management/Switches and Counters/Edge_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在灰度像素流中查找对象的边缘"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Edge Detector 模块使用 Sobel、Prewitt 或 Roberts 方法在灰度像素流中查找边缘。模块将输入像素与导数近似矩阵进行卷积，以查找沿两个正交方向的像素幅值梯度。然后，它将梯度的平方和与可配置阈值的平方进行比较，以确定这些梯度是否表示边缘。 默认情况下，模块以像素值流的形式返回二值图像。像素值为 1 表示该像素是边缘。您可以禁用边缘输出。您还可以启用每个像素在两个正交方向上的梯度值输出。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("pixel", "input", "输入像素流 scalar | vector"),
    ("ctrl", "input", "与像素流关联的控制信号 pixelcontrol bus"),
    ("Th", "input", "阈值 scalar"),
    ("Edge", "output", "布尔像素值，指示该像素是否为边缘 scalar | vector"),
    ("Gv,Gh", "output", "垂直和水平梯度 scalar | vector"),
    ("G45,G135", "output", "正交梯度 scalar | vector"),
    ("ctrl", "output", "与像素流关联的控制信号 pixelcontrol bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "边缘检测算法", "choice", "Sobel"),
    ("Output the binary image", "Output the binary image", "启用边缘输出端口", "toggle", "on"),
    ("Output the gradient components", "Output the gradient components", "启用梯度输出端口", "toggle", "off"),
    ("Source of threshold value", "Source of threshold value", "指示边缘的梯度阈值来源", "choice", "Property"),
    ("Threshold value", "Threshold value", "指示边缘的梯度阈值", "value", "20"),
    ("Line buffer size", "Line buffer size", "行内存缓冲区的大小", "value", "2048"),
    ("Padding method", "Padding method", "填充方法", "choice", "Symmetric"),
    ("Rounding mode", "Rounding mode", "内部定点计算的舍入方法", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "内部定点计算的溢出操作", "toggle", "off"),
    ("Gradient Data Type", "Gradient Data Type", "梯度输出端口的数据类型", "value", "Inherit via internal rule"),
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
        parts.append("边缘检测算法 = Sobel")
    elif _same(_v, "Sobel"):
        parts.append("边缘检测算法 = Sobel")
    elif _same(_v, "Prewitt"):
        parts.append("边缘检测算法 = Prewitt")
    elif _same(_v, "Roberts"):
        parts.append("边缘检测算法 = Roberts")
    else:
        parts.append("边缘检测算法 = " + _one(_v))
    # Output the binary image：开关量，if/else 分支
    _v = _get(values, "Output the binary image")
    if _v is None:
        parts.append("启用边缘输出端口 = 开")
    elif _on(_v):
        parts.append("启用边缘输出端口 = 开")
    else:
        parts.append("启用边缘输出端口 = 关")
    # Output the gradient components：开关量，if/else 分支
    _v = _get(values, "Output the gradient components")
    if _v is None:
        parts.append("启用梯度输出端口 = 关")
    elif _on(_v):
        parts.append("启用梯度输出端口 = 开")
    else:
        parts.append("启用梯度输出端口 = 关")
    # Source of threshold value：选择量，按文档取值分支
    _v = _get(values, "Source of threshold value")
    if _v is None:
        parts.append("指示边缘的梯度阈值来源 = Property")
    elif _same(_v, "Property"):
        parts.append("指示边缘的梯度阈值来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("指示边缘的梯度阈值来源 = Input port")
    else:
        parts.append("指示边缘的梯度阈值来源 = " + _one(_v))
    # Threshold value：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold value")
    if _v in (None, ''):
        parts.append("指示边缘的梯度阈值 = 20")
    else:
        parts.append("指示边缘的梯度阈值 = " + _one(_v))
    # Line buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Line buffer size")
    if _v in (None, ''):
        parts.append("行内存缓冲区的大小 = 2048")
    else:
        parts.append("行内存缓冲区的大小 = " + _one(_v))
    # Padding method：选择量，按文档取值分支
    _v = _get(values, "Padding method")
    if _v is None:
        parts.append("填充方法 = Symmetric")
    elif _same(_v, "Symmetric"):
        parts.append("填充方法 = Symmetric")
    elif _same(_v, "None"):
        parts.append("填充方法 = None")
    else:
        parts.append("填充方法 = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Floor"):
        parts.append("内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("内部定点计算的舍入方法 = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("内部定点计算的舍入方法 = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("内部定点计算的舍入方法 = Nearest")
    elif _same(_v, "Round"):
        parts.append("内部定点计算的舍入方法 = Round")
    elif _same(_v, "Zero"):
        parts.append("内部定点计算的舍入方法 = Zero")
    else:
        parts.append("内部定点计算的舍入方法 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("内部定点计算的溢出操作 = 关")
    elif _on(_v):
        parts.append("内部定点计算的溢出操作 = 开")
    else:
        parts.append("内部定点计算的溢出操作 = 关")
    # Gradient Data Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Gradient Data Type")
    if _v in (None, ''):
        parts.append("梯度输出端口的数据类型 = Inherit via internal rule")
    else:
        parts.append("梯度输出端口的数据类型 = " + _one(_v))

