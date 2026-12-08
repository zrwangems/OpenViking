# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Operations/Pad.md
"""块描述：Pad（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Pad"
TITLE = "Pad"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Pad.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Pad or truncate specified dimension(s)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Pad block extends or crops the dimensions of an input signal by padding or truncating along its columns, rows, columns and rows, or along any other dimension(s) that you specify."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "Data input scalar | vector | matrix | N -D array"),
    ("Output 1", "output", "Padded or truncated output scalar | vector | matrix | N -D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Pad over", "Pad over", "Dimension over which to pad or truncate", "choice", "Columns"),
    ("Dimensions to pad", "Dimensions to pad", "Specify dimension over which to pad or truncate", "value", "1"),
    ("Pad value source", "Pad value source", "Source of pad value", "choice", "Specify via dialog"),
    ("Pad value", "Pad value", "Pad value", "value", "0"),
    ("Output column mode", "Output column mode", "Mode of specifying column length", "choice", "User-specified"),
    ("Column size", "Column size", "Column length of output", "value", "1"),
    ("Output row mode", "Output row mode", "Mode of specifying row length", "choice", "User-specified"),
    ("Row size", "Row size", "Row length of output", "value", "1"),
    ("Specify", "Specify", "Specify output size or pad size", "choice", "Output size"),
    ("Output size mode", "Output size mode", "Mode of specifying output length", "choice", "User-specified"),
    ("Output size", "Output size", "Output length along specified dimension", "value", "1"),
    ("Pad size at beginning", "Pad size at beginning", "Specify number of values to add to beginning of input signal", "value", "0"),
    ("Pad size at end", "Pad size at end", "Specify number of values to add to end of input signal", "value", "0"),
    ("Pad signal at", "Pad signal at", "Specify where to pad or truncate signal", "choice", "End"),
    ("Action when truncation occurs", "Action when truncation occurs", "Action to take when truncation occurs", "choice", "None"),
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
    # Pad over：选择量，按文档取值分支
    _v = _get(values, "Pad over")
    if _v is None:
        parts.append("Dimension over which to pad or truncate = Columns")
    elif _same(_v, "Columns"):
        parts.append("Dimension over which to pad or truncate = Columns")
    elif _same(_v, "Rows"):
        parts.append("Dimension over which to pad or truncate = Rows")
    elif _same(_v, "Columns and rows"):
        parts.append("Dimension over which to pad or truncate = Columns and rows")
    elif _same(_v, "None"):
        parts.append("Dimension over which to pad or truncate = None")
    elif _same(_v, "Specified dimensions"):
        parts.append("Dimension over which to pad or truncate = Specified dimensions")
    else:
        parts.append("Dimension over which to pad or truncate = " + _one(_v))
    # Dimensions to pad：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions to pad")
    if _v in (None, ''):
        parts.append("Specify dimension over which to pad or truncate = 1")
    else:
        parts.append("Specify dimension over which to pad or truncate = " + _one(_v))
    # Pad value source：选择量，按文档取值分支
    _v = _get(values, "Pad value source")
    if _v is None:
        parts.append("Source of pad value = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of pad value = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of pad value = Input port")
    else:
        parts.append("Source of pad value = " + _one(_v))
    # Pad value：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad value")
    if _v in (None, ''):
        parts.append("Pad value = 0")
    else:
        parts.append("Pad value = " + _one(_v))
    # Output column mode：选择量，按文档取值分支
    _v = _get(values, "Output column mode")
    if _v is None:
        parts.append("Mode of specifying column length = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("Mode of specifying column length = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("Mode of specifying column length = Next power of two")
    else:
        parts.append("Mode of specifying column length = " + _one(_v))
    # Column size：要填值或数据，取实例值或占位符
    _v = _get(values, "Column size")
    if _v in (None, ''):
        parts.append("Column length of output = 1")
    else:
        parts.append("Column length of output = " + _one(_v))
    # Output row mode：选择量，按文档取值分支
    _v = _get(values, "Output row mode")
    if _v is None:
        parts.append("Mode of specifying row length = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("Mode of specifying row length = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("Mode of specifying row length = Next power of two")
    else:
        parts.append("Mode of specifying row length = " + _one(_v))
    # Row size：要填值或数据，取实例值或占位符
    _v = _get(values, "Row size")
    if _v in (None, ''):
        parts.append("Row length of output = 1")
    else:
        parts.append("Row length of output = " + _one(_v))
    # Specify：选择量，按文档取值分支
    _v = _get(values, "Specify")
    if _v is None:
        parts.append("Specify output size or pad size = Output size")
    elif _same(_v, "Output size"):
        parts.append("Specify output size or pad size = Output size")
    elif _same(_v, "Pad size"):
        parts.append("Specify output size or pad size = Pad size")
    else:
        parts.append("Specify output size or pad size = " + _one(_v))
    # Output size mode：选择量，按文档取值分支
    _v = _get(values, "Output size mode")
    if _v is None:
        parts.append("Mode of specifying output length = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("Mode of specifying output length = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("Mode of specifying output length = Next power of two")
    else:
        parts.append("Mode of specifying output length = " + _one(_v))
    # Output size：要填值或数据，取实例值或占位符
    _v = _get(values, "Output size")
    if _v in (None, ''):
        parts.append("Output length along specified dimension = 1")
    else:
        parts.append("Output length along specified dimension = " + _one(_v))
    # Pad size at beginning：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad size at beginning")
    if _v in (None, ''):
        parts.append("Specify number of values to add to beginning of input signal = 0")
    else:
        parts.append("Specify number of values to add to beginning of input signal = " + _one(_v))
    # Pad size at end：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad size at end")
    if _v in (None, ''):
        parts.append("Specify number of values to add to end of input signal = 0")
    else:
        parts.append("Specify number of values to add to end of input signal = " + _one(_v))
    # Pad signal at：选择量，按文档取值分支
    _v = _get(values, "Pad signal at")
    if _v is None:
        parts.append("Specify where to pad or truncate signal = End")
    elif _same(_v, "End"):
        parts.append("Specify where to pad or truncate signal = End")
    elif _same(_v, "Beginning"):
        parts.append("Specify where to pad or truncate signal = Beginning")
    elif _same(_v, "Beginning and end"):
        parts.append("Specify where to pad or truncate signal = Beginning and end")
    else:
        parts.append("Specify where to pad or truncate signal = " + _one(_v))
    # Action when truncation occurs：选择量，按文档取值分支
    _v = _get(values, "Action when truncation occurs")
    if _v is None:
        parts.append("Action to take when truncation occurs = None")
    elif _same(_v, "None"):
        parts.append("Action to take when truncation occurs = None")
    elif _same(_v, "Warning"):
        parts.append("Action to take when truncation occurs = Warning")
    elif _same(_v, "Error"):
        parts.append("Action to take when truncation occurs = Error")
    else:
        parts.append("Action to take when truncation occurs = " + _one(_v))

