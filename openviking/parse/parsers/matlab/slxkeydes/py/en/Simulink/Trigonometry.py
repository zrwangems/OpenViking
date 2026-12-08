# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Math Operations/Trigonometric_Function.md
"""块描述：Trigonometry（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Trigonometry"
TITLE = "Trigonometric Function"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Math Operations/Trigonometric_Function.md",
    "Simulink/Quick Insert/Math Operations/Acos.md",
    "Simulink/Quick Insert/Math Operations/Acosh.md",
    "Simulink/Quick Insert/Math Operations/Asin.md",
    "Simulink/Quick Insert/Math Operations/Asinh.md",
    "Simulink/Quick Insert/Math Operations/Atan.md",
    "Simulink/Quick Insert/Math Operations/Atan2.md",
    "Simulink/Quick Insert/Math Operations/Atan2_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Atanh.md",
    "Simulink/Quick Insert/Math Operations/Cos.md",
    "Simulink/Quick Insert/Math Operations/Cos_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Cos_jSin.md",
    "Simulink/Quick Insert/Math Operations/Cosh.md",
    "Simulink/Quick Insert/Math Operations/Sin.md",
    "Simulink/Quick Insert/Math Operations/SinCos.md",
    "Simulink/Quick Insert/Math Operations/SinCos_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Sin_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Sinh.md",
    "Simulink/Quick Insert/Math Operations/Tan.md",
    "Simulink/Quick Insert/Math Operations/Tanh.md",
    "HDL Coder/HDL Floating Point Operations/ACosh.md",
    "HDL Coder/HDL Floating Point Operations/ASinh.md",
    "HDL Coder/HDL Floating Point Operations/ATanh.md",
    "HDL Coder/HDL Floating Point Operations/Acos.md",
    "HDL Coder/HDL Floating Point Operations/Asin.md",
    "HDL Coder/HDL Floating Point Operations/Atan.md",
    "HDL Coder/HDL Floating Point Operations/Cosh.md",
    "HDL Coder/HDL Floating Point Operations/Sinh.md",
    "HDL Coder/HDL Floating Point Operations/Tan.md",
    "HDL Coder/HDL Floating Point Operations/Tanh.md",
    "HDL Coder/Math Operations/Trigonometric_Function.md",
    "HDL Coder/HDL Floating Point Operations/Atan2.md",
    "HDL Coder/HDL Floating Point Operations/Cos.md",
    "HDL Coder/HDL Floating Point Operations/Sin.md",
    "HDL Coder/HDL Floating Point Operations/Sincos.md",
    "HDL Coder/HDL Floating Point Operations/cos_jsin.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Specified trigonometric function on input"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Trigonometric Function block performs common trigonometric functions and outputs the result in rad or rev. You can select one of these functions from the Function parameter list."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix"),
    ("Port_2", "input", "x -axis or real part of the function argument for atan2 scalar | vector | matrix"),
    ("Port_1", "output", "Specified trigonometric function of input scalar | vector | matrix"),
    ("sin", "output", "Sine of input signal scalar | vector | matrix"),
    ("cos", "output", "Cosine of input signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "Function", "Trigonometric function", "value", "sin"),
    ("Approximation method", "Approximation method", "CORDIC, Lookup, or none", "choice", "None"),
    ("Interpolation method", "Interpolation method", "Method of interpolation between breakpoint values", "choice", "Linear point-slope"),
    ("Number of iterations", "Number of iterations", "Number of iterations for", "value", "CORDIC algorithm 11"),
    ("Angle unit", "Angle unit", "Angle unit", "choice", "radian"),
    ("Number of data points", "Number of data points", "Number of data points for lookup table", "value", "16"),
    ("Output signal type", "Output signal type", "Complexity of output signal", "choice", "auto"),
    ("Remove protection against out-of-range input", "Remove protection against out-of-range input", "Remove protection against out-of-range input", "toggle", "off"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Table data type", "Table data type", "Data type of table", "choice", "Inherit: Inherit via input"),
    ("Mode", "Mode", "Category of data to specify", "value", "Inherit"),
    ("Signedness", "Signedness", "Specify signed or unsigned", "choice", "Signed"),
    ("Scaling", "Scaling", "Method for scaling fixed-point data Binary point", "value", None),
    ("Data type override", "Data type override", "Specify data type override mode for this signal", "choice", "Inherit"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Fraction length", "Fraction length", "Specify fraction length for fixed-point data type", "value", "0"),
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
    # Function：要填值或数据，取实例值或占位符
    _v = _get(values, "Function")
    if _v in (None, ''):
        parts.append("Trigonometric function = sin")
    else:
        parts.append("Trigonometric function = " + _one(_v))
    # Approximation method：选择量，按文档取值分支
    _v = _get(values, "Approximation method")
    if _v is None:
        parts.append("CORDIC, Lookup, or none = None")
    elif _same(_v, "None"):
        parts.append("CORDIC, Lookup, or none = None")
    elif _same(_v, "CORDIC"):
        parts.append("CORDIC, Lookup, or none = CORDIC")
    elif _same(_v, "Lookup"):
        parts.append("CORDIC, Lookup, or none = Lookup")
    else:
        parts.append("CORDIC, Lookup, or none = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Method of interpolation between breakpoint values = Linear point-slope")
    elif _same(_v, "Linear point-slope"):
        parts.append("Method of interpolation between breakpoint values = Linear point-slope")
    elif _same(_v, "Flat"):
        parts.append("Method of interpolation between breakpoint values = Flat")
    else:
        parts.append("Method of interpolation between breakpoint values = " + _one(_v))
    # Number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("Number of iterations for = CORDIC algorithm 11")
    else:
        parts.append("Number of iterations for = " + _one(_v))
    # Angle unit：选择量，按文档取值分支
    _v = _get(values, "Angle unit")
    if _v is None:
        parts.append("Angle unit = radian")
    elif _same(_v, "radian"):
        parts.append("Angle unit = radian")
    elif _same(_v, "revolution"):
        parts.append("Angle unit = revolution")
    else:
        parts.append("Angle unit = " + _one(_v))
    # Number of data points：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points")
    if _v in (None, ''):
        parts.append("Number of data points for lookup table = 16")
    else:
        parts.append("Number of data points for lookup table = " + _one(_v))
    # Output signal type：选择量，按文档取值分支
    _v = _get(values, "Output signal type")
    if _v is None:
        parts.append("Complexity of output signal = auto")
    elif _same(_v, "auto"):
        parts.append("Complexity of output signal = auto")
    elif _same(_v, "real"):
        parts.append("Complexity of output signal = real")
    elif _same(_v, "complex"):
        parts.append("Complexity of output signal = complex")
    else:
        parts.append("Complexity of output signal = " + _one(_v))
    # Remove protection against out-of-range input：开关量，if/else 分支
    _v = _get(values, "Remove protection against out-of-range input")
    if _v is None:
        parts.append("Remove protection against out-of-range input = off")
    elif _on(_v):
        parts.append("Remove protection against out-of-range input = on")
    else:
        parts.append("Remove protection against out-of-range input = off")
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Table data type：选择量，按文档取值分支
    _v = _get(values, "Table data type")
    if _v is None:
        parts.append("Data type of table = Inherit: Inherit via input")
    elif _same(_v, "Inherit: Inherit via input"):
        parts.append("Data type of table = Inherit: Inherit via input")
    elif _same(_v, "double"):
        parts.append("Data type of table = double")
    elif _same(_v, "single"):
        parts.append("Data type of table = single")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Data type of table = fixdt(1,16,0)")
    else:
        parts.append("Data type of table = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("Category of data to specify = Inherit")
    else:
        parts.append("Category of data to specify = " + _one(_v))
    # Signedness：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("Specify signed or unsigned = Signed")
    elif _same(_v, "Signed"):
        parts.append("Specify signed or unsigned = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("Specify signed or unsigned = Unsigned")
    else:
        parts.append("Specify signed or unsigned = " + _one(_v))
    # Scaling：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling")
    if _v not in (None, ''):
        parts.append("Method for scaling fixed-point data Binary point = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Off"):
        parts.append("Specify data type override mode for this signal = Off")
    else:
        parts.append("Specify data type override mode for this signal = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of the word that holds the quantized integer = 16")
    else:
        parts.append("Bit size of the word that holds the quantized integer = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Specify fraction length for fixed-point data type = 0")
    else:
        parts.append("Specify fraction length for fixed-point data type = " + _one(_v))

