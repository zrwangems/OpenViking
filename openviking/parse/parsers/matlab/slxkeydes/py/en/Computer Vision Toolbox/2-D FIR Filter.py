# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Filtering/b_2_D_FIR_Filter.md
"""块描述：2-D FIR Filter（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "2-D FIR Filter"
TITLE = "2-D FIR Filter"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Filtering/b_2_D_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "2-D FIR filter on input matrix"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The 2-D FIR Filter block filters a 2-D grayscale image using a 2-D finite impulse response (FIR) filter represented as a 2-D coefficient matrix or a pair of separable filter coefficient vectors."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I", "input", "Input image matrix"),
    ("H", "input", "Filter coefficients matrix"),
    ("HV", "input", "Vertical filter coefficients vector"),
    ("HH", "input", "Horizontal filter coefficients vector"),
    ("PVal", "input", "Pad value scalar"),
    ("Output", "output", "Filtered output image matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Separable filter coefficients", "Separable filter coefficients", "Filter coefficients are separable", "toggle", "off"),
    ("Coefficient source", "Coefficient source", "Source of filter coefficients", "choice", "Specify via dialog"),
    ("Coefficients", "Coefficients", "Filter coefficients", "value", "[1 0; 0 -1]"),
    ("Vertical coefficients (across height)", "Vertical coefficients (across height)", "Vertical filter coefficients", "value", "[4 0]"),
    ("Horizontal coefficients (across height)", "Horizontal coefficients (across height)", "Horizontal filter coefficients", "value", "[4 0]"),
    ("Output size", "Output size", "Size of filtered image", "choice", "Full"),
    ("Padding options", "Padding options", "Padding method", "choice", "Constant"),
    ("Pad value source", "Pad value source", "Source of padding value", "choice", "Specify via dialog"),
    ("Pad value", "Pad value", "Padding value", "value", "0"),
    ("Filtering based on", "Filtering based on", "Method of filtering", "choice", "Convolution"),
    ("Lock data type settings against change by the fixed-point tools", "Lock data type settings against change by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Separable filter coefficients：开关量，if/else 分支
    _v = _get(values, "Separable filter coefficients")
    if _v is None:
        parts.append("Filter coefficients are separable = off")
    elif _on(_v):
        parts.append("Filter coefficients are separable = on")
    else:
        parts.append("Filter coefficients are separable = off")
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("Source of filter coefficients = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of filter coefficients = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of filter coefficients = Input port")
    else:
        parts.append("Source of filter coefficients = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("Filter coefficients = [1 0; 0 -1]")
    else:
        parts.append("Filter coefficients = " + _one(_v))
    # Vertical coefficients (across height)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical coefficients (across height)")
    if _v in (None, ''):
        parts.append("Vertical filter coefficients = [4 0]")
    else:
        parts.append("Vertical filter coefficients = " + _one(_v))
    # Horizontal coefficients (across height)：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal coefficients (across height)")
    if _v in (None, ''):
        parts.append("Horizontal filter coefficients = [4 0]")
    else:
        parts.append("Horizontal filter coefficients = " + _one(_v))
    # Output size：选择量，按文档取值分支
    _v = _get(values, "Output size")
    if _v is None:
        parts.append("Size of filtered image = Full")
    elif _same(_v, "Full"):
        parts.append("Size of filtered image = Full")
    elif _same(_v, "Same as input port I"):
        parts.append("Size of filtered image = Same as input port I")
    elif _same(_v, "Valid"):
        parts.append("Size of filtered image = Valid")
    else:
        parts.append("Size of filtered image = " + _one(_v))
    # Padding options：选择量，按文档取值分支
    _v = _get(values, "Padding options")
    if _v is None:
        parts.append("Padding method = Constant")
    elif _same(_v, "Constant"):
        parts.append("Padding method = Constant")
    elif _same(_v, "Replicate"):
        parts.append("Padding method = Replicate")
    elif _same(_v, "Symmetric"):
        parts.append("Padding method = Symmetric")
    elif _same(_v, "Circular"):
        parts.append("Padding method = Circular")
    else:
        parts.append("Padding method = " + _one(_v))
    # Pad value source：选择量，按文档取值分支
    _v = _get(values, "Pad value source")
    if _v is None:
        parts.append("Source of padding value = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of padding value = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of padding value = Input port")
    else:
        parts.append("Source of padding value = " + _one(_v))
    # Pad value：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad value")
    if _v in (None, ''):
        parts.append("Padding value = 0")
    else:
        parts.append("Padding value = " + _one(_v))
    # Filtering based on：选择量，按文档取值分支
    _v = _get(values, "Filtering based on")
    if _v is None:
        parts.append("Method of filtering = Convolution")
    elif _same(_v, "Convolution"):
        parts.append("Method of filtering = Convolution")
    elif _same(_v, "Correlation"):
        parts.append("Method of filtering = Correlation")
    else:
        parts.append("Method of filtering = " + _one(_v))
    # Lock data type settings against change by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against change by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

