# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP HDL Toolbox/Filtering/Biquad_Filter.md
"""块描述：Biquad Filter（DSP HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Biquad Filter"
TITLE = "Biquad Filter"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/Biquad_Filter.md",
    "DSP System Toolbox HDL Support/Filtering/Biquad_Filter.md",
    "DSP System Toolbox/Filtering/Filter Implementations/Biquad_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model biquadratic IIR (SOS) filters"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Biquad Filter block independently filters each channel of the input signal with the specified biquadratic infinite impulse response (IIR) filter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Data input vector | matrix"),
    ("Num", "input", "Numerator coefficients matrix"),
    ("Den", "input", "Denominator coefficients matrix"),
    ("g", "input", "Scale values row vector"),
    ("Out", "output", "Filtered output vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "Mode of operation", "choice", "Dialog parameters"),
    ("Filter", "Filter", "Name of filter object", "choice", "BQF"),
    ("Filter structure", "Filter structure", "Filter structure Direct form", "choice", "II transposed"),
    ("SOS Matrix (Mx6)", "SOS Matrix (Mx6)", "SOS matrix", "value", "[1 0.3 0.4 1 0.1 0.2]"),
    ("Scale values", "Scale values", "Scale values", "value", "1"),
    ("Initial conditions", "Initial conditions", "Initial conditions", "value", "0"),
    ("Initial conditions on zeros side", "Initial conditions on zeros side", "Initial conditions on zeros side", "value", "0"),
    ("Initial conditions on poles side", "Initial conditions on poles side", "Initial conditions on poles side", "value", "0"),
    ("Scale values mode", "Scale values mode", "Mode to specify scale values Specify via input port", "choice", "(g)"),
    ("Action when the a0 values of the SOS matrix are not one", "Action when the a0 values of the SOS matrix are not one", "Action when a0 values of SOS matrix are not one", "choice", "Warning"),
    ("Optimize unity scale values", "Optimize unity scale values", "Optimize unity scale values", "toggle", "on"),
    ("Input processing", "Input processing", "Input processing Columns as channels", "choice", "(frame based)"),
    ("View Filter Response", "View Filter Response", "View filter response button", "action", None),
    ("Rounding mode", "Rounding mode", "Rounding mode", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Section input", "Section input", "Section input data type", "choice", "Same as input"),
    ("Section output", "Section output", "Section output data type", "choice", "Same as section input"),
    ("Multiplicand", "Multiplicand", "Multiplicand data type", "choice", "Same as output"),
    ("Coefficients", "Coefficients", "Coefficients data type", "choice", "Same word length as input"),
    ("Product output", "Product output", "Product output data type", "choice", "Same as input"),
    ("Accumulator", "Accumulator", "Accumulator data type", "choice", "Same as product output"),
    ("States", "States", "States data type", "choice", "Same as accumulator"),
    ("Output", "Output", "Output data type", "choice", "Same as accumulator"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Lock data type settings", "toggle", "off"),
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
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("Mode of operation = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("Mode of operation = Dialog parameters")
    elif _same(_v, "Input port(s)"):
        parts.append("Mode of operation = Input port(s)")
    elif _same(_v, "Filter object"):
        parts.append("Mode of operation = Filter object")
    else:
        parts.append("Mode of operation = " + _one(_v))
    # Filter：选择量，按文档取值分支
    _v = _get(values, "Filter")
    if _v is None:
        parts.append("Name of filter object = BQF")
    elif _same(_v, "BQF"):
        parts.append("Name of filter object = BQF")
    elif _same(_v, "dsp.BiquadFilter System object name"):
        parts.append("Name of filter object = dsp.BiquadFilter System object name")
    else:
        parts.append("Name of filter object = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("Filter structure Direct form = II transposed")
    elif _same(_v, "II transposed"):
        parts.append("Filter structure Direct form = II transposed")
    elif _same(_v, "Direct form I"):
        parts.append("Filter structure Direct form = Direct form I")
    elif _same(_v, "Direct form I transposed"):
        parts.append("Filter structure Direct form = Direct form I transposed")
    elif _same(_v, "Direct form II"):
        parts.append("Filter structure Direct form = Direct form II")
    else:
        parts.append("Filter structure Direct form = " + _one(_v))
    # SOS Matrix (Mx6)：要填值或数据，取实例值或占位符
    _v = _get(values, "SOS Matrix (Mx6)")
    if _v in (None, ''):
        parts.append("SOS matrix = [1 0.3 0.4 1 0.1 0.2]")
    else:
        parts.append("SOS matrix = " + _one(_v))
    # Scale values：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale values")
    if _v in (None, ''):
        parts.append("Scale values = 1")
    else:
        parts.append("Scale values = " + _one(_v))
    # Initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("Initial conditions = 0")
    else:
        parts.append("Initial conditions = " + _one(_v))
    # Initial conditions on zeros side：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions on zeros side")
    if _v in (None, ''):
        parts.append("Initial conditions on zeros side = 0")
    else:
        parts.append("Initial conditions on zeros side = " + _one(_v))
    # Initial conditions on poles side：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions on poles side")
    if _v in (None, ''):
        parts.append("Initial conditions on poles side = 0")
    else:
        parts.append("Initial conditions on poles side = " + _one(_v))
    # Scale values mode：选择量，按文档取值分支
    _v = _get(values, "Scale values mode")
    if _v is None:
        parts.append("Mode to specify scale values Specify via input port = (g)")
    elif _same(_v, "(g)"):
        parts.append("Mode to specify scale values Specify via input port = (g)")
    elif _same(_v, "Assume all are unity and optimize"):
        parts.append("Mode to specify scale values Specify via input port = Assume all are unity and optimize")
    else:
        parts.append("Mode to specify scale values Specify via input port = " + _one(_v))
    # Action when the a0 values of the SOS matrix are not one：选择量，按文档取值分支
    _v = _get(values, "Action when the a0 values of the SOS matrix are not one")
    if _v is None:
        parts.append("Action when a0 values of SOS matrix are not one = Warning")
    elif _same(_v, "Warning"):
        parts.append("Action when a0 values of SOS matrix are not one = Warning")
    elif _same(_v, "None"):
        parts.append("Action when a0 values of SOS matrix are not one = None")
    elif _same(_v, "Error"):
        parts.append("Action when a0 values of SOS matrix are not one = Error")
    else:
        parts.append("Action when a0 values of SOS matrix are not one = " + _one(_v))
    # Optimize unity scale values：开关量，if/else 分支
    _v = _get(values, "Optimize unity scale values")
    if _v is None:
        parts.append("Optimize unity scale values = on")
    elif _on(_v):
        parts.append("Optimize unity scale values = on")
    else:
        parts.append("Optimize unity scale values = off")
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Input processing Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Input processing Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Input processing Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Input processing Columns as channels = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("View filter response")
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode = Floor")
    else:
        parts.append("Rounding mode = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Section input：选择量，按文档取值分支
    _v = _get(values, "Section input")
    if _v is None:
        parts.append("Section input data type = Same as input")
    elif _same(_v, "Same as input"):
        parts.append("Section input data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Section input data type = Binary point scaling")
    else:
        parts.append("Section input data type = " + _one(_v))
    # Section output：选择量，按文档取值分支
    _v = _get(values, "Section output")
    if _v is None:
        parts.append("Section output data type = Same as section input")
    elif _same(_v, "Same as section input"):
        parts.append("Section output data type = Same as section input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Section output data type = Binary point scaling")
    else:
        parts.append("Section output data type = " + _one(_v))
    # Multiplicand：选择量，按文档取值分支
    _v = _get(values, "Multiplicand")
    if _v is None:
        parts.append("Multiplicand data type = Same as output")
    elif _same(_v, "Same as output"):
        parts.append("Multiplicand data type = Same as output")
    elif _same(_v, "Binary point scaling"):
        parts.append("Multiplicand data type = Binary point scaling")
    else:
        parts.append("Multiplicand data type = " + _one(_v))
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("Coefficients data type = Same word length as input")
    elif _same(_v, "Same word length as input"):
        parts.append("Coefficients data type = Same word length as input")
    elif _same(_v, "Specify word length"):
        parts.append("Coefficients data type = Specify word length")
    elif _same(_v, "Binary point scaling"):
        parts.append("Coefficients data type = Binary point scaling")
    else:
        parts.append("Coefficients data type = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output data type = Same as input")
    elif _same(_v, "Same as input"):
        parts.append("Product output data type = Same as input")
    elif _same(_v, "Inherit via internal rule"):
        parts.append("Product output data type = Inherit via internal rule")
    elif _same(_v, "Binary point scaling"):
        parts.append("Product output data type = Binary point scaling")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator data type = Same as product output")
    elif _same(_v, "Same as product output"):
        parts.append("Accumulator data type = Same as product output")
    elif _same(_v, "Same as input"):
        parts.append("Accumulator data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Accumulator data type = Binary point scaling")
    else:
        parts.append("Accumulator data type = " + _one(_v))
    # States：选择量，按文档取值分支
    _v = _get(values, "States")
    if _v is None:
        parts.append("States data type = Same as accumulator")
    elif _same(_v, "Same as accumulator"):
        parts.append("States data type = Same as accumulator")
    elif _same(_v, "Same as input"):
        parts.append("States data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("States data type = Binary point scaling")
    else:
        parts.append("States data type = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output data type = Same as accumulator")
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
        parts.append("Lock data type settings = off")
    elif _on(_v):
        parts.append("Lock data type settings = on")
    else:
        parts.append("Lock data type settings = off")

