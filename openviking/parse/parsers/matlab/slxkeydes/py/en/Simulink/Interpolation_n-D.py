# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Lookup Tables/Interpolation_Using_Prelookup.md
"""块描述：Interpolation_n-D（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Interpolation_n-D"
TITLE = "Interpolation Using Prelookup"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Lookup Tables/Interpolation_Using_Prelookup.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Use precalculated index and fraction values to accelerate approximation of N-dimensional function"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Interpolation Using Prelookup block is most efficient when used with the Prelookup block. The Prelookup block calculates the index and interval fraction that specify how its input value u relates to the breakpoint data set."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("k1", "input", "Index, k, for the first dimension of the table scalar | vector | matrix"),
    ("f1", "input", "Fraction, f, for the first dimension of the table scalar | vector | matrix"),
    ("kn", "input", "Index, k, for the n -th dimension of the table scalar | vector | matrix"),
    ("fn", "input", "Fraction, f, for the n -th dimension of the table scalar | vector | matrix"),
    ("kf1", "input", "Input containing index k and fraction f bus object"),
    ("kfn", "input", "Input containing index k and fraction f bus object"),
    ("sm", "input", "Select and interpolate a subset of the table data scalar | vector | matrix"),
    ("T", "input", "Table data scalar | vector | matrix | n-d array"),
    ("Port_1", "output", "Approximation of N-dimensional function scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of dimensions", "Number of dimensions", "Number of table data dimensions", "value", "2"),
    ("Require index and fraction as bus", "Require index and fraction as bus", "Index and fraction inputs can be combined in a bus", "toggle", "off"),
    ("Specification", "Specification", "Choose how to enter table data", "choice", "Explicit values"),
    ("Source", "Source", "Source of table data", "choice", "Dialog"),
    ("Value", "Value", "Specify table data values sqrt([1:11]' *", "value", "[1:11])"),
    ("Name", "Name", "Name of a Simulink.LookupTable object Simulink.LookupTable object", "value", None),
    ("Interpolation method", "Interpolation method", "Select Linear point-slope, Flat, Nearest, or Linear Lagrange", "choice", "Linear point-slope"),
    ("Extrapolation method", "Extrapolation method", "Method of handling input that falls outside the range of the breakpoint data set", "choice", "Linear"),
    ("Valid index input may reach last index", "Valid index input may reach last index", "Allow inputs to access the last elements of table data", "toggle", "off"),
    ("Assume index is within range", "Assume index is within range", "Option to check for out-of-range index values", "toggle", "off"),
    ("Diagnostic for out-of-range input", "Diagnostic for out-of-range input", "Block action when input is out of range", "choice", "None"),
    ("Number of sub-table selection dimensions", "Number of sub-table selection dimensions", "Number of dimensions of the output computation subtable", "value", "0"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Table data", "Table data", "Data type of table values", "value", "Inherit: Same as output"),
    ("Table minimum", "Table minimum", "Minimum value of table data", "value", "[]"),
    ("Table maximum", "Table maximum", "Maximum value of table data", "value", "[]"),
    ("Intermediate results", "Intermediate results", "Data type of intermediate results", "value", "Inherit: Inherit via internal rule"),
    ("Output", "Output", "Output data type Inherit: Inherit from", "value", "'Table data'"),
    ("Output minimum", "Output minimum", "Minimum value the block can output", "value", "[]"),
    ("Output maximum", "Output maximum", "Maximum value the block can output", "value", "[]"),
    ("Internal rule priority", "Internal rule priority", "Internal rule for intermediate calculations", "choice", "Speed"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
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
    # Number of dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of dimensions")
    if _v in (None, ''):
        parts.append("Number of table data dimensions = 2")
    else:
        parts.append("Number of table data dimensions = " + _one(_v))
    # Require index and fraction as bus：开关量，if/else 分支
    _v = _get(values, "Require index and fraction as bus")
    if _v is None:
        parts.append("Index and fraction inputs can be combined in a bus = off")
    elif _on(_v):
        parts.append("Index and fraction inputs can be combined in a bus = on")
    else:
        parts.append("Index and fraction inputs can be combined in a bus = off")
    # Specification：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("Choose how to enter table data = Explicit values")
    elif _same(_v, "Explicit values"):
        parts.append("Choose how to enter table data = Explicit values")
    elif _same(_v, "Lookup table object"):
        parts.append("Choose how to enter table data = Lookup table object")
    else:
        parts.append("Choose how to enter table data = " + _one(_v))
    # Source：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("Source of table data = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of table data = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of table data = Input port")
    else:
        parts.append("Source of table data = " + _one(_v))
    # Value：要填值或数据，取实例值或占位符
    _v = _get(values, "Value")
    if _v in (None, ''):
        parts.append("Specify table data values sqrt([1:11]' * = [1:11])")
    else:
        parts.append("Specify table data values sqrt([1:11]' * = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v not in (None, ''):
        parts.append("Name of a Simulink.LookupTable object Simulink.LookupTable object = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Select Linear point-slope, Flat, Nearest, or Linear Lagrange = Linear point-slope")
    elif _same(_v, "Linear point-slope"):
        parts.append("Select Linear point-slope, Flat, Nearest, or Linear Lagrange = Linear point-slope")
    elif _same(_v, "Nearest"):
        parts.append("Select Linear point-slope, Flat, Nearest, or Linear Lagrange = Nearest")
    elif _same(_v, "Flat"):
        parts.append("Select Linear point-slope, Flat, Nearest, or Linear Lagrange = Flat")
    elif _same(_v, "Linear Lagrange"):
        parts.append("Select Linear point-slope, Flat, Nearest, or Linear Lagrange = Linear Lagrange")
    else:
        parts.append("Select Linear point-slope, Flat, Nearest, or Linear Lagrange = " + _one(_v))
    # Extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("Method of handling input that falls outside the range of the breakpoint data set = Linear")
    elif _same(_v, "Linear"):
        parts.append("Method of handling input that falls outside the range of the breakpoint data set = Linear")
    elif _same(_v, "Clip"):
        parts.append("Method of handling input that falls outside the range of the breakpoint data set = Clip")
    else:
        parts.append("Method of handling input that falls outside the range of the breakpoint data set = " + _one(_v))
    # Valid index input may reach last index：开关量，if/else 分支
    _v = _get(values, "Valid index input may reach last index")
    if _v is None:
        parts.append("Allow inputs to access the last elements of table data = off")
    elif _on(_v):
        parts.append("Allow inputs to access the last elements of table data = on")
    else:
        parts.append("Allow inputs to access the last elements of table data = off")
    # Assume index is within range：开关量，if/else 分支
    _v = _get(values, "Assume index is within range")
    if _v is None:
        parts.append("Option to check for out-of-range index values = off")
    elif _on(_v):
        parts.append("Option to check for out-of-range index values = on")
    else:
        parts.append("Option to check for out-of-range index values = off")
    # Diagnostic for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for out-of-range input")
    if _v is None:
        parts.append("Block action when input is out of range = None")
    elif _same(_v, "None"):
        parts.append("Block action when input is out of range = None")
    elif _same(_v, "Warning"):
        parts.append("Block action when input is out of range = Warning")
    elif _same(_v, "Error"):
        parts.append("Block action when input is out of range = Error")
    else:
        parts.append("Block action when input is out of range = " + _one(_v))
    # Number of sub-table selection dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sub-table selection dimensions")
    if _v in (None, ''):
        parts.append("Number of dimensions of the output computation subtable = 0")
    else:
        parts.append("Number of dimensions of the output computation subtable = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Table data：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("Data type of table values = Inherit: Same as output")
    else:
        parts.append("Data type of table values = " + _one(_v))
    # Table minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Table minimum")
    if _v in (None, ''):
        parts.append("Minimum value of table data = []")
    else:
        parts.append("Minimum value of table data = " + _one(_v))
    # Table maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Table maximum")
    if _v in (None, ''):
        parts.append("Maximum value of table data = []")
    else:
        parts.append("Maximum value of table data = " + _one(_v))
    # Intermediate results：要填值或数据，取实例值或占位符
    _v = _get(values, "Intermediate results")
    if _v in (None, ''):
        parts.append("Data type of intermediate results = Inherit: Inherit via internal rule")
    else:
        parts.append("Data type of intermediate results = " + _one(_v))
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("Output data type Inherit: Inherit from = 'Table data'")
    else:
        parts.append("Output data type Inherit: Inherit from = " + _one(_v))
    # Output minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("Minimum value the block can output = []")
    else:
        parts.append("Minimum value the block can output = " + _one(_v))
    # Output maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("Maximum value the block can output = []")
    else:
        parts.append("Maximum value the block can output = " + _one(_v))
    # Internal rule priority：选择量，按文档取值分支
    _v = _get(values, "Internal rule priority")
    if _v is None:
        parts.append("Internal rule for intermediate calculations = Speed")
    elif _same(_v, "Speed"):
        parts.append("Internal rule for intermediate calculations = Speed")
    elif _same(_v, "Precision"):
        parts.append("Internal rule for intermediate calculations = Precision")
    else:
        parts.append("Internal rule for intermediate calculations = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")

