# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Statistics/Variance.md
"""块描述：Variance（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Variance"
TITLE = "Variance"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Statistics/Variance.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Variance of input or sequence of inputs"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Variance block computes the unbiased variance of each row or column of the input, or along vectors of a specified dimension of the input. It can also compute the variance of the entire input."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Data input vector | matrix | N -D array"),
    ("Rst", "input", "Reset port scalar"),
    ("Port_1", "output", "Variance along the specified dimension scalar | vector | matrix | N -D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Running variance", "Running variance", "Option to select running variance", "toggle", "off"),
    ("Find the variance value over", "Find the variance value over", "Dimension over which variance is computed", "choice", "Each column"),
    ("Dimension", "Dimension", "Custom dimension", "value", "1"),
    ("Input processing", "Input processing", "Method to process the input in running mode Columns as channels", "choice", "(frame based)"),
    ("Reset port", "Reset port", "Reset event", "choice", "None"),
    ("Rounding mode", "Rounding mode", "Method of rounding operation", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Input-squared product output", "Input-squared product output", "Data type of the input-squared term", "choice", "Same as input"),
    ("Input-sum-squared product", "Input-sum-squared product", "Data type of the input-sum-squared term", "choice", "Same as input-squared product"),
    ("Accumulator", "Accumulator", "Accumulator data type", "choice", "Same as input-squared product"),
    ("Output", "Output", "Output data type", "choice", "Same as input-squared product"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Running variance：开关量，if/else 分支
    _v = _get(values, "Running variance")
    if _v is None:
        parts.append("Option to select running variance = off")
    elif _on(_v):
        parts.append("Option to select running variance = on")
    else:
        parts.append("Option to select running variance = off")
    # Find the variance value over：选择量，按文档取值分支
    _v = _get(values, "Find the variance value over")
    if _v is None:
        parts.append("Dimension over which variance is computed = Each column")
    elif _same(_v, "Each column"):
        parts.append("Dimension over which variance is computed = Each column")
    elif _same(_v, "Entire input"):
        parts.append("Dimension over which variance is computed = Entire input")
    elif _same(_v, "Each row"):
        parts.append("Dimension over which variance is computed = Each row")
    elif _same(_v, "Specified dimension"):
        parts.append("Dimension over which variance is computed = Specified dimension")
    else:
        parts.append("Dimension over which variance is computed = " + _one(_v))
    # Dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension")
    if _v in (None, ''):
        parts.append("Custom dimension = 1")
    else:
        parts.append("Custom dimension = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Method to process the input in running mode Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Method to process the input in running mode Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Method to process the input in running mode Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Method to process the input in running mode Columns as channels = " + _one(_v))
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
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Method of rounding operation = Floor")
    else:
        parts.append("Method of rounding operation = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Input-squared product output：选择量，按文档取值分支
    _v = _get(values, "Input-squared product output")
    if _v is None:
        parts.append("Data type of the input-squared term = Same as input")
    elif _same(_v, "Same as input"):
        parts.append("Data type of the input-squared term = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Data type of the input-squared term = Binary point scaling")
    else:
        parts.append("Data type of the input-squared term = " + _one(_v))
    # Input-sum-squared product：选择量，按文档取值分支
    _v = _get(values, "Input-sum-squared product")
    if _v is None:
        parts.append("Data type of the input-sum-squared term = Same as input-squared product")
    elif _same(_v, "Same as input-squared product"):
        parts.append("Data type of the input-sum-squared term = Same as input-squared product")
    elif _same(_v, "Binary point scaling"):
        parts.append("Data type of the input-sum-squared term = Binary point scaling")
    else:
        parts.append("Data type of the input-sum-squared term = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator data type = Same as input-squared product")
    elif _same(_v, "Same as input-squared product"):
        parts.append("Accumulator data type = Same as input-squared product")
    elif _same(_v, "Same as input"):
        parts.append("Accumulator data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Accumulator data type = Binary point scaling")
    else:
        parts.append("Accumulator data type = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output data type = Same as input-squared product")
    elif _same(_v, "Same as input-squared product"):
        parts.append("Output data type = Same as input-squared product")
    elif _same(_v, "Same as accumulator"):
        parts.append("Output data type = Same as accumulator")
    elif _same(_v, "Same as input"):
        parts.append("Output data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Output data type = Binary point scaling")
    else:
        parts.append("Output data type = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

