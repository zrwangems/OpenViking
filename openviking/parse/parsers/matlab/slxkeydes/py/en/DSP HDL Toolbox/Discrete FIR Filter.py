# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP HDL Toolbox/Filtering/Discrete_FIR_Filter.md
"""块描述：Discrete FIR Filter（DSP HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Discrete FIR Filter"
TITLE = "Discrete FIR Filter"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/Discrete_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Finite-impulse response filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Discrete FIR Filter block models finite-impulse response filter architectures optimized for HDL code generation."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "Input data scalar | column vector | row vector"),
    ("valid", "input", "Indicates valid input data scalar"),
    ("coeff", "input", "Filter coefficients (Parallel interface) real or complex row vector"),
    ("coeff", "input", "Filter coefficients (Memory interface) real or complex scalar"),
    ("caddr", "input", "Filter coefficient address (Memory interface) scalar"),
    ("cwren", "input", "Filter coefficients write enable (Memory interface) scalar"),
    ("cdone", "input", "Filter coefficient write complete (Memory interface) scalar"),
    ("reset", "input", "Clears internal states scalar"),
    ("data", "output", "Filtered output data scalar | column vector | row vector"),
    ("valid", "output", "Indicates valid output data scalar"),
    ("ready", "output", "Indicates block is ready for new input data scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "Source of filter coefficients", "choice", "Property"),
    ("Coefficients", "Coefficients", "Discrete FIR filter coefficients", "value", "[0.5, 0.5]"),
    ("Coefficients prototype", "Coefficients prototype", "Prototype filter coefficients", "value", "[]"),
    ("Filter structure", "Filter structure", "HDL filter architecture", "choice", "Direct form systolic"),
    ("Specify serialization factor as", "Specify serialization factor as", "Rule to define serial implementation", "value", "Minimum number of cycles between valid input samples"),
    ("Number of cycles", "Number of cycles", "Serialization requirement for input timing", "value", "2"),
    ("Number of multipliers", "Number of multipliers", "Serialization requirement for resource usage", "value", "2"),
    ("Optimize symmetric coefficients", "Optimize symmetric coefficients", "Share multipliers for symmetric coefficients with frame-based input", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "Rounding mode for type-casting the output", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Overflow handling for type-casting the output", "toggle", "off"),
    ("Output", "Output", "Data type of filter output", "choice", "Inherit: Inherit via internal rule"),
    ("Enable reset input port", "Enable reset input port", "Option to enable reset input port", "toggle", "off"),
    ("Use HDL global reset", "Use HDL global reset", "Option to connect data path registers to generated HDL global reset signal", "toggle", "off"),
    ("Coefficient multiplication", "Coefficient multiplication", "Coefficient multiplier implementation in hardware", "choice", "Multiplier"),
    ("Use multiplier for +/- 1 and power of 2 coefficients", "Use multiplier for +/- 1 and power of 2 coefficients", "Special-value coefficient multiplier implementation in hardware", "toggle", "on"),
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
        parts.append("Source of filter coefficients = Property")
    elif _same(_v, "Property"):
        parts.append("Source of filter coefficients = Property")
    elif _same(_v, "Input port (Parallel interface)"):
        parts.append("Source of filter coefficients = Input port (Parallel interface)")
    elif _same(_v, "Input port (Memory interface)"):
        parts.append("Source of filter coefficients = Input port (Memory interface)")
    else:
        parts.append("Source of filter coefficients = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("Discrete FIR filter coefficients = [0.5, 0.5]")
    else:
        parts.append("Discrete FIR filter coefficients = " + _one(_v))
    # Coefficients prototype：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients prototype")
    if _v in (None, ''):
        parts.append("Prototype filter coefficients = []")
    else:
        parts.append("Prototype filter coefficients = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("HDL filter architecture = Direct form systolic")
    elif _same(_v, "Direct form systolic"):
        parts.append("HDL filter architecture = Direct form systolic")
    elif _same(_v, "Direct form transposed"):
        parts.append("HDL filter architecture = Direct form transposed")
    elif _same(_v, "Partly serial systolic"):
        parts.append("HDL filter architecture = Partly serial systolic")
    else:
        parts.append("HDL filter architecture = " + _one(_v))
    # Specify serialization factor as：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify serialization factor as")
    if _v in (None, ''):
        parts.append("Rule to define serial implementation = Minimum number of cycles between valid input samples")
    else:
        parts.append("Rule to define serial implementation = " + _one(_v))
    # Number of cycles：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cycles")
    if _v in (None, ''):
        parts.append("Serialization requirement for input timing = 2")
    else:
        parts.append("Serialization requirement for input timing = " + _one(_v))
    # Number of multipliers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of multipliers")
    if _v in (None, ''):
        parts.append("Serialization requirement for resource usage = 2")
    else:
        parts.append("Serialization requirement for resource usage = " + _one(_v))
    # Optimize symmetric coefficients：开关量，if/else 分支
    _v = _get(values, "Optimize symmetric coefficients")
    if _v is None:
        parts.append("Share multipliers for symmetric coefficients with frame-based input = on")
    elif _on(_v):
        parts.append("Share multipliers for symmetric coefficients with frame-based input = on")
    else:
        parts.append("Share multipliers for symmetric coefficients with frame-based input = off")
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("Rounding mode for type-casting the output = Floor")
    elif _same(_v, "Floor"):
        parts.append("Rounding mode for type-casting the output = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("Rounding mode for type-casting the output = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("Rounding mode for type-casting the output = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("Rounding mode for type-casting the output = Nearest")
    elif _same(_v, "Round"):
        parts.append("Rounding mode for type-casting the output = Round")
    elif _same(_v, "Zero"):
        parts.append("Rounding mode for type-casting the output = Zero")
    else:
        parts.append("Rounding mode for type-casting the output = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Overflow handling for type-casting the output = off")
    elif _on(_v):
        parts.append("Overflow handling for type-casting the output = on")
    else:
        parts.append("Overflow handling for type-casting the output = off")
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Data type of filter output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of filter output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("Data type of filter output = Inherit: Same word length as input")
    else:
        parts.append("Data type of filter output = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("Option to enable reset input port = off")
    elif _on(_v):
        parts.append("Option to enable reset input port = on")
    else:
        parts.append("Option to enable reset input port = off")
    # Use HDL global reset：开关量，if/else 分支
    _v = _get(values, "Use HDL global reset")
    if _v is None:
        parts.append("Option to connect data path registers to generated HDL global reset signal = off")
    elif _on(_v):
        parts.append("Option to connect data path registers to generated HDL global reset signal = on")
    else:
        parts.append("Option to connect data path registers to generated HDL global reset signal = off")
    # Coefficient multiplication：选择量，按文档取值分支
    _v = _get(values, "Coefficient multiplication")
    if _v is None:
        parts.append("Coefficient multiplier implementation in hardware = Multiplier")
    elif _same(_v, "Multiplier"):
        parts.append("Coefficient multiplier implementation in hardware = Multiplier")
    elif _same(_v, "CSD/Factored-CSD"):
        parts.append("Coefficient multiplier implementation in hardware = CSD/Factored-CSD")
    else:
        parts.append("Coefficient multiplier implementation in hardware = " + _one(_v))
    # Use multiplier for +/- 1 and power of 2 coefficients：开关量，if/else 分支
    _v = _get(values, "Use multiplier for +/- 1 and power of 2 coefficients")
    if _v is None:
        parts.append("Special-value coefficient multiplier implementation in hardware = on")
    elif _on(_v):
        parts.append("Special-value coefficient multiplier implementation in hardware = on")
    else:
        parts.append("Special-value coefficient multiplier implementation in hardware = off")

