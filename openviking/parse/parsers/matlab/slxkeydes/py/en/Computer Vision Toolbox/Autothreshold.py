# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Conversions/Autothreshold.md
"""块描述：Autothreshold（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Autothreshold"
TITLE = "Autothreshold"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Conversions/Autothreshold.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Convert intensity image to binary image"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Autothreshold block converts an intensity image to a binary image using a threshold value. This block uses Otsu's method to determine the threshold."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I", "input", "Input image matrix"),
    ("BW", "output", "Output binary image matrix"),
    ("Th", "output", "Threshold value scalar"),
    ("EMetric", "output", "Effectiveness metric value scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Thresholding operator", "Thresholding operator", "Specify thresholding operator", "choice", ">"),
    ("Output threshold", "Output threshold", "Output threshold", "toggle", "off"),
    ("Output effectiveness metric", "Output effectiveness metric", "Output effectiveness metric", "toggle", "off"),
    ("Specify data range", "Specify data range", "Specify input pixel value range", "toggle", "off"),
    ("Minimum value of input", "Minimum value of input", "Minimum input pixel value", "value", "0"),
    ("Maximum value of input", "Maximum value of input", "Maximum input pixel value", "value", "255"),
    ("When data range is exceeded", "When data range is exceeded", "Operation to perform when data range is exceeded", "choice", "Ignore"),
    ("Scale threshold", "Scale threshold", "Specify scale threshold", "toggle", "off"),
    ("Threshold scaling factor", "Threshold scaling factor", "Scale factor for thresholding", "value", "1"),
    ("Lock data type settings against change by the fixed-point tools", "Lock data type settings against change by the fixed-point tools", "Data type override", "toggle", "off"),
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
    # Thresholding operator：选择量，按文档取值分支
    _v = _get(values, "Thresholding operator")
    if _v is None:
        parts.append("Specify thresholding operator = >")
    elif _same(_v, ">"):
        parts.append("Specify thresholding operator = >")
    elif _same(_v, "<="):
        parts.append("Specify thresholding operator = <=")
    else:
        parts.append("Specify thresholding operator = " + _one(_v))
    # Output threshold：开关量，if/else 分支
    _v = _get(values, "Output threshold")
    if _v is None:
        parts.append("Output threshold = off")
    elif _on(_v):
        parts.append("Output threshold = on")
    else:
        parts.append("Output threshold = off")
    # Output effectiveness metric：开关量，if/else 分支
    _v = _get(values, "Output effectiveness metric")
    if _v is None:
        parts.append("Output effectiveness metric = off")
    elif _on(_v):
        parts.append("Output effectiveness metric = on")
    else:
        parts.append("Output effectiveness metric = off")
    # Specify data range：开关量，if/else 分支
    _v = _get(values, "Specify data range")
    if _v is None:
        parts.append("Specify input pixel value range = off")
    elif _on(_v):
        parts.append("Specify input pixel value range = on")
    else:
        parts.append("Specify input pixel value range = off")
    # Minimum value of input：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum value of input")
    if _v in (None, ''):
        parts.append("Minimum input pixel value = 0")
    else:
        parts.append("Minimum input pixel value = " + _one(_v))
    # Maximum value of input：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum value of input")
    if _v in (None, ''):
        parts.append("Maximum input pixel value = 255")
    else:
        parts.append("Maximum input pixel value = " + _one(_v))
    # When data range is exceeded：选择量，按文档取值分支
    _v = _get(values, "When data range is exceeded")
    if _v is None:
        parts.append("Operation to perform when data range is exceeded = Ignore")
    elif _same(_v, "Ignore"):
        parts.append("Operation to perform when data range is exceeded = Ignore")
    elif _same(_v, "Saturate"):
        parts.append("Operation to perform when data range is exceeded = Saturate")
    elif _same(_v, "Warn and saturate"):
        parts.append("Operation to perform when data range is exceeded = Warn and saturate")
    elif _same(_v, "Error"):
        parts.append("Operation to perform when data range is exceeded = Error")
    else:
        parts.append("Operation to perform when data range is exceeded = " + _one(_v))
    # Scale threshold：开关量，if/else 分支
    _v = _get(values, "Scale threshold")
    if _v is None:
        parts.append("Specify scale threshold = off")
    elif _on(_v):
        parts.append("Specify scale threshold = on")
    else:
        parts.append("Specify scale threshold = off")
    # Threshold scaling factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold scaling factor")
    if _v in (None, ''):
        parts.append("Scale factor for thresholding = 1")
    else:
        parts.append("Scale factor for thresholding = " + _one(_v))
    # Lock data type settings against change by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against change by the fixed-point tools")
    if _v is None:
        parts.append("Data type override = off")
    elif _on(_v):
        parts.append("Data type override = on")
    else:
        parts.append("Data type override = off")

