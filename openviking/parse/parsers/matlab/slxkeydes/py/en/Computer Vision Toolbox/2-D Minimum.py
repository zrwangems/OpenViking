# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Statistics/b_2_D_Minimum.md
"""块描述：2-D Minimum（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "2-D Minimum"
TITLE = "2-D Minimum"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Statistics/b_2_D_Minimum.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Find minimum values in input or sequence of inputs"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The 2-D Minimum block identifies the value, and optionally the position, of the smallest element in the input. The input can be a vector, a matrix, or an N-D array."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input array scalar | vector | matrix | N -D array"),
    ("Rst", "input", "Reset running minimum scalar"),
    ("ROI", "input", "Region of interest four-element vector | m -by-4 matrix | M -by- N matrix"),
    ("Label", "input", "Label matrix matrix of nonnegative integers"),
    ("Label Numbers", "input", "Label values of ROIs M -element vector"),
    ("Val", "output", "Minimum values of input scalar | vector | matrix | N -D array"),
    ("Idx", "output", "Indices of minimum values in the input scalar | vector | matrix | N -D array"),
    ("Flag", "output", "ROI Validation scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mode", "Mode", "Output mode Value and", "choice", "Index"),
    ("Index Base", "Index Base", "Index for first element", "choice", "One"),
    ("Find the minimum value over", "Find the minimum value over", "Dimension along which minimum is computed", "choice", "Entire input"),
    ("Dimension", "Dimension", "Custom dimension", "value", "1"),
    ("Reset port", "Reset port", "Reset event", "choice", "None"),
    ("Enable ROI processing", "Enable ROI processing", "Compute minimum value within ROI", "toggle", "off"),
    ("ROI type", "ROI type", "Format of ROI", "value", "Rectangles"),
    ("ROI portion to process", "ROI portion to process", "Portion of ROI in which to calculate minimum Entire", "choice", "ROI"),
    ("Output", "Output", "Calculate individual or universal minimum for ROIs Individual statistics for each", "choice", "ROI"),
    ("Output flag indicating if ROI is within image bounds", "Output flag indicating if ROI is within image bounds", "Enable Flag port", "toggle", "off"),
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
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("Output mode Value and = Index")
    elif _same(_v, "Index"):
        parts.append("Output mode Value and = Index")
    elif _same(_v, "Value"):
        parts.append("Output mode Value and = Value")
    elif _same(_v, "Running"):
        parts.append("Output mode Value and = Running")
    else:
        parts.append("Output mode Value and = " + _one(_v))
    # Index Base：选择量，按文档取值分支
    _v = _get(values, "Index Base")
    if _v is None:
        parts.append("Index for first element = One")
    elif _same(_v, "One"):
        parts.append("Index for first element = One")
    elif _same(_v, "Zero"):
        parts.append("Index for first element = Zero")
    else:
        parts.append("Index for first element = " + _one(_v))
    # Find the minimum value over：选择量，按文档取值分支
    _v = _get(values, "Find the minimum value over")
    if _v is None:
        parts.append("Dimension along which minimum is computed = Entire input")
    elif _same(_v, "Entire input"):
        parts.append("Dimension along which minimum is computed = Entire input")
    elif _same(_v, "Each row"):
        parts.append("Dimension along which minimum is computed = Each row")
    elif _same(_v, "Each column"):
        parts.append("Dimension along which minimum is computed = Each column")
    elif _same(_v, "Specified dimension"):
        parts.append("Dimension along which minimum is computed = Specified dimension")
    else:
        parts.append("Dimension along which minimum is computed = " + _one(_v))
    # Dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension")
    if _v in (None, ''):
        parts.append("Custom dimension = 1")
    else:
        parts.append("Custom dimension = " + _one(_v))
    # Reset port：选择量，按文档取值分支
    _v = _get(values, "Reset port")
    if _v is None:
        parts.append("Reset event = None")
    elif _same(_v, "None"):
        parts.append("Reset event = None")
    elif _same(_v, "Rising edge"):
        parts.append("Reset event = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Reset event = Falling edge")
    elif _same(_v, "Either edge"):
        parts.append("Reset event = Either edge")
    elif _same(_v, "Non-zero sample"):
        parts.append("Reset event = Non-zero sample")
    else:
        parts.append("Reset event = " + _one(_v))
    # Enable ROI processing：开关量，if/else 分支
    _v = _get(values, "Enable ROI processing")
    if _v is None:
        parts.append("Compute minimum value within ROI = off")
    elif _on(_v):
        parts.append("Compute minimum value within ROI = on")
    else:
        parts.append("Compute minimum value within ROI = off")
    # ROI type：要填值或数据，取实例值或占位符
    _v = _get(values, "ROI type")
    if _v in (None, ''):
        parts.append("Format of ROI = Rectangles")
    else:
        parts.append("Format of ROI = " + _one(_v))
    # ROI portion to process：选择量，按文档取值分支
    _v = _get(values, "ROI portion to process")
    if _v is None:
        parts.append("Portion of ROI in which to calculate minimum Entire = ROI")
    elif _same(_v, "ROI"):
        parts.append("Portion of ROI in which to calculate minimum Entire = ROI")
    elif _same(_v, "ROI perimeter"):
        parts.append("Portion of ROI in which to calculate minimum Entire = ROI perimeter")
    else:
        parts.append("Portion of ROI in which to calculate minimum Entire = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Calculate individual or universal minimum for ROIs Individual statistics for each = ROI")
    elif _same(_v, "ROI"):
        parts.append("Calculate individual or universal minimum for ROIs Individual statistics for each = ROI")
    elif _same(_v, "Single statistic for all ROIs"):
        parts.append("Calculate individual or universal minimum for ROIs Individual statistics for each = Single statistic for all ROIs")
    else:
        parts.append("Calculate individual or universal minimum for ROIs Individual statistics for each = " + _one(_v))
    # Output flag indicating if ROI is within image bounds：开关量，if/else 分支
    _v = _get(values, "Output flag indicating if ROI is within image bounds")
    if _v is None:
        parts.append("Enable Flag port = off")
    elif _on(_v):
        parts.append("Enable Flag port = on")
    else:
        parts.append("Enable Flag port = off")
    # Lock data type settings against change by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against change by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

