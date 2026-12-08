# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Math Operations/Reciprocal_Sqrt.md
"""块描述：Sqrt（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sqrt"
TITLE = "Reciprocal Sqrt"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Math Operations/Reciprocal_Sqrt.md",
    "Simulink/Math Operations/Signed_Sqrt.md",
    "Simulink/Math Operations/Sqrt.md",
    "Simulink/Quick Insert/Math Operations/Reciprocal_Square_Root.md",
    "Simulink/Quick Insert/Math Operations/Signed_Square_Root.md",
    "Simulink/Quick Insert/Math Operations/Square_Root.md",
    "HDL Coder/HDL Floating Point Operations/Reciprocal_Sqrt.md",
    "HDL Coder/HDL Floating Point Operations/Sqrt.md",
    "HDL Coder/Math Operations/Reciprocal_Sqrt.md",
    "HDL Coder/Math Operations/Sqrt.md",
    "HDL Coder/HDL Floating Point Operations/SignedSqrt.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Calculate square root, signed square root, or reciprocal of square root"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Sqrt block calculates the square root, signed square root, or reciprocal of square root on the input signal. Select one of the following functions from the Function parameter list. The block icon changes to match the function."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix"),
    ("Port_1", "output", "Output signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "Function", "Function the block performs", "choice", "sqrt"),
    ("Output signal type", "Output signal type", "Output signal type", "choice", "auto"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Method", "Method", "Method to compute reciprocal of square root", "choice", "Exact"),
    ("Number of iterations", "Number of iterations", "Number of iterations used for Newton", "value", "Raphson algorithm 3"),
    ("Intermediate results data type", "Intermediate results data type", "Data type of intermediate results", "value", "Inherit: Inherit via internal rule"),
    ("Output", "Output", "Output data type", "value", "Inherit: Same as first input"),
    ("Minimum", "Minimum", "Minimum output value for range checking", "value", "[]"),
    ("Maximum", "Maximum", "Maximum output value for range checking", "value", "[]"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "on"),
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
    # Function：选择量，按文档取值分支
    _v = _get(values, "Function")
    if _v is None:
        parts.append("Function the block performs = sqrt")
    elif _same(_v, "sqrt"):
        parts.append("Function the block performs = sqrt")
    elif _same(_v, "signedSqrt"):
        parts.append("Function the block performs = signedSqrt")
    elif _same(_v, "rSqrt"):
        parts.append("Function the block performs = rSqrt")
    else:
        parts.append("Function the block performs = " + _one(_v))
    # Output signal type：选择量，按文档取值分支
    _v = _get(values, "Output signal type")
    if _v is None:
        parts.append("Output signal type = auto")
    elif _same(_v, "auto"):
        parts.append("Output signal type = auto")
    elif _same(_v, "real"):
        parts.append("Output signal type = real")
    elif _same(_v, "complex"):
        parts.append("Output signal type = complex")
    else:
        parts.append("Output signal type = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("Method to compute reciprocal of square root = Exact")
    elif _same(_v, "Exact"):
        parts.append("Method to compute reciprocal of square root = Exact")
    elif _same(_v, "Newton-Raphson"):
        parts.append("Method to compute reciprocal of square root = Newton-Raphson")
    else:
        parts.append("Method to compute reciprocal of square root = " + _one(_v))
    # Number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("Number of iterations used for Newton = Raphson algorithm 3")
    else:
        parts.append("Number of iterations used for Newton = " + _one(_v))
    # Intermediate results data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Intermediate results data type")
    if _v in (None, ''):
        parts.append("Data type of intermediate results = Inherit: Inherit via internal rule")
    else:
        parts.append("Data type of intermediate results = " + _one(_v))
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: Same as first input")
    else:
        parts.append("Output data type = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum output value for range checking = []")
    else:
        parts.append("Minimum output value for range checking = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum output value for range checking = []")
    else:
        parts.append("Maximum output value for range checking = " + _one(_v))
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = on")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")

