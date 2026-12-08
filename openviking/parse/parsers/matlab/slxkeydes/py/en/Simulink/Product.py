# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Commonly Used Blocks/Product.md
"""块描述：Product（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Product"
TITLE = "Product"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Product.md",
    "Simulink/Math Operations/Product.md",
    "Simulink/Math Operations/Product_of_Elements.md",
    "Simulink/Math Operations/Divide.md",
    "Simulink/Matrix Operations/Matrix_Multiply.md",
    "Simulink/Quick Insert/Math Operations/Matrix_Divide.md",
    "Simulink/Quick Insert/Math Operations/Matrix_Multiply.md",
    "Simulink/Quick Insert/Math Operations/Reciprocal.md",
    "HDL Coder/Commonly Used Blocks/Product.md",
    "HDL Coder/HDL Floating Point Operations/Product.md",
    "HDL Coder/HDL Floating Point Operations/Product_of_Elements.md",
    "HDL Coder/Math Operations/Product.md",
    "HDL Coder/Math Operations/Product_of_Elements.md",
    "HDL Coder/HDL Floating Point Operations/Divide.md",
    "HDL Coder/Math Operations/Divide.md",
    "HDL Coder/Math Operations/MatrixMultiply.md",
    "HDL Coder/HDL Floating Point Operations/Reciprocal.md",
    "HDL Coder/Math Operations/Reciprocal.md",
    "DSP System Toolbox/Math Functions/Matrices and Linear Algebra/Matrix Operations/Matrix_Multiply.md",
    "Deep Learning Toolbox/Shallow Neural Networks/Net Input Functions/netprod.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Multiply and divide scalars and nonscalars or multiply and invert matrices"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Product block outputs the result of multiplying two inputs: two scalars, a scalar and a nonscalar, or two nonscalars that have the same dimensions. The default parameter values that specify this behavior are: Multiplication:。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "First input to multiply or divide scalar | vector | matrix | N-D array"),
    ("Port_N", "input", "Nth input to multiply or divide scalar | vector | matrix | N-D array"),
    ("X", "input", "Input signal to multiply scalar | vector | matrix | N-D array"),
    ("÷", "input", "Input signal to divide or invert scalar | vector | matrix | N-D array"),
    ("*", "input", "Input signal to multiply scalar | vector | matrix | N-D array"),
    ("Inv", "input", "Input signal to divide or invert scalar | vector | matrix | N-D array"),
    ("Port_1", "output", "Output computed by multiplying, dividing, or inverting inputs scalar | vector | matrix | N-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of inputs", "Number of inputs", "Control number of inputs and type of operation", "value", "2"),
    ("Multiplication", "Multiplication", "Element-wise", "value", None),
    ("Apply over", "Apply over", "How to apply function along specified dimensions", "choice", "All dimensions"),
    ("Dimension", "Dimension", "Dimension along which to multiply", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Require all inputs to have the same data type", "Require all inputs to have the same data type", "Require that all inputs have the same data type", "toggle", "off"),
    ("Output minimum", "Output minimum", "Minimum output value for range checking", "value", "[]"),
    ("Output maximum", "Output maximum", "Maximum output value for range checking", "value", "[]"),
    ("Output data type", "Output data type", "Specify the output data type", "value", "Inherit: Inherit via internal rule"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding Output data type", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Mode", "Mode", "Select data type mode", "choice", "Inherit"),
    ("Data type override", "Data type override", "Specify data type override mode for this signal", "choice", "Inherit"),
    ("Signedness", "Signedness", "Specify signed or unsigned", "choice", "Signed"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Fraction length", "Fraction length", "Specify fraction length for fixed-point data type", "value", "0"),
    ("Scaling", "Scaling", "Method for scaling fixed-point data", "choice", "Best precision"),
    ("Slope", "Slope", "Specify slope for the fixed-point data type", "value", "2^0"),
    ("Bias", "Bias", "Specify bias for the fixed-point data type", "value", "0"),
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
    # Number of inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("Control number of inputs and type of operation = 2")
    else:
        parts.append("Control number of inputs and type of operation = " + _one(_v))
    # Multiplication：要填值或数据，取实例值或占位符
    _v = _get(values, "Multiplication")
    if _v not in (None, ''):
        parts.append("Element-wise = " + _one(_v))
    # Apply over：选择量，按文档取值分支
    _v = _get(values, "Apply over")
    if _v is None:
        parts.append("How to apply function along specified dimensions = All dimensions")
    elif _same(_v, "All dimensions"):
        parts.append("How to apply function along specified dimensions = All dimensions")
    elif _same(_v, "Specified dimension"):
        parts.append("How to apply function along specified dimensions = Specified dimension")
    else:
        parts.append("How to apply function along specified dimensions = " + _one(_v))
    # Dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension")
    if _v in (None, ''):
        parts.append("Dimension along which to multiply = 1")
    else:
        parts.append("Dimension along which to multiply = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Require all inputs to have the same data type：开关量，if/else 分支
    _v = _get(values, "Require all inputs to have the same data type")
    if _v is None:
        parts.append("Require that all inputs have the same data type = off")
    elif _on(_v):
        parts.append("Require that all inputs have the same data type = on")
    else:
        parts.append("Require that all inputs have the same data type = off")
    # Output minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("Minimum output value for range checking = []")
    else:
        parts.append("Minimum output value for range checking = " + _one(_v))
    # Output maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("Maximum output value for range checking = []")
    else:
        parts.append("Maximum output value for range checking = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Specify the output data type = Inherit: Inherit via internal rule")
    else:
        parts.append("Specify the output data type = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding Output data type = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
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
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("Select data type mode = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Select data type mode = Inherit")
    elif _same(_v, "Built in"):
        parts.append("Select data type mode = Built in")
    elif _same(_v, "Fixed Point"):
        parts.append("Select data type mode = Fixed Point")
    else:
        parts.append("Select data type mode = " + _one(_v))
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
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Binary point"):
        parts.append("Method for scaling fixed-point data = Binary point")
    elif _same(_v, "Slope and bias"):
        parts.append("Method for scaling fixed-point data = Slope and bias")
    else:
        parts.append("Method for scaling fixed-point data = " + _one(_v))
    # Slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("Specify slope for the fixed-point data type = 2^0")
    else:
        parts.append("Specify slope for the fixed-point data type = " + _one(_v))
    # Bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v in (None, ''):
        parts.append("Specify bias for the fixed-point data type = 0")
    else:
        parts.append("Specify bias for the fixed-point data type = " + _one(_v))

