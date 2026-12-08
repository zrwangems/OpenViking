# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Analysis & Enhancement/Median_Filter.md
"""块描述：Median Filter（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Median Filter"
TITLE = "Median Filter"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Analysis & Enhancement/Median_Filter.md",
    "Computer Vision Toolbox/Filtering/Median_Filter.md",
    "Vision HDL Toolbox/Analysis & Enhancement/Median_Filter.md",
    "Vision HDL Toolbox/Filtering/Median_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "执行二维中值滤波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Median Filter 模块对输入图像的每个像素应用中值滤波。对于每个 M×N 邻域，该滤波器用邻域的中值替换中心值。如果邻域具有中心元素，则该模块用中值替换中心像素，如下图所示。 如果邻域没有精确的中心，则该模块偏向邻域的左上角。在此图中，中值已放置于在邻域中心相交的四个像素的左上角像素中。 该模块对输入图像的边缘进行填充以进行滤波。这会导致图像两侧 M/2 个像素以内以及顶部或底部 N/2 个像素以内的像素出现失真。 中值对极端值的敏感度低于均值。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I", "input", "输入图像 matrix"),
    ("PVal", "input", "填充值 scalar"),
    ("Port_1", "output", "输出图像 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Neighborhood size", "Neighborhood size", "邻域窗口大小", "value", "[3 3]"),
    ("Output size", "Output size", "输出大小确定方法 Same as input port", "choice", "I"),
    ("Padding options", "Padding options", "填充方法", "choice", "Symmetric"),
    ("Pad value source", "Pad value source", "常量填充值的来源", "choice", "Specify via dialog"),
    ("Pad value", "Pad value", "填充值", "value", "0"),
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
    # Neighborhood size：要填值或数据，取实例值或占位符
    _v = _get(values, "Neighborhood size")
    if _v in (None, ''):
        parts.append("邻域窗口大小 = [3 3]")
    else:
        parts.append("邻域窗口大小 = " + _one(_v))
    # Output size：选择量，按文档取值分支
    _v = _get(values, "Output size")
    if _v is None:
        parts.append("输出大小确定方法 Same as input port = I")
    elif _same(_v, "I"):
        parts.append("输出大小确定方法 Same as input port = I")
    elif _same(_v, "Valid"):
        parts.append("输出大小确定方法 Same as input port = Valid")
    else:
        parts.append("输出大小确定方法 Same as input port = " + _one(_v))
    # Padding options：选择量，按文档取值分支
    _v = _get(values, "Padding options")
    if _v is None:
        parts.append("填充方法 = Symmetric")
    elif _same(_v, "Symmetric"):
        parts.append("填充方法 = Symmetric")
    elif _same(_v, "Constant"):
        parts.append("填充方法 = Constant")
    elif _same(_v, "Replicate"):
        parts.append("填充方法 = Replicate")
    elif _same(_v, "Circular"):
        parts.append("填充方法 = Circular")
    else:
        parts.append("填充方法 = " + _one(_v))
    # Pad value source：选择量，按文档取值分支
    _v = _get(values, "Pad value source")
    if _v is None:
        parts.append("常量填充值的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("常量填充值的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("常量填充值的来源 = Input port")
    else:
        parts.append("常量填充值的来源 = " + _one(_v))
    # Pad value：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad value")
    if _v in (None, ''):
        parts.append("填充值 = 0")
    else:
        parts.append("填充值 = " + _one(_v))

