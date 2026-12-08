# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Commonly Used Blocks/Relational_Operator.md
"""块描述：RelationalOperator（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RelationalOperator"
TITLE = "Relational Operator"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Relational_Operator.md",
    "Simulink/Logic and Bit Operations/Relational_Operator.md",
    "Simulink/Quick Insert/Logic and Bit Operations/Equal.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GT.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GTE.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GreaterThan.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GreaterThanOrEqual.md",
    "Simulink/Quick Insert/Logic and Bit Operations/IsFinite.md",
    "Simulink/Quick Insert/Logic and Bit Operations/IsInf.md",
    "Simulink/Quick Insert/Logic and Bit Operations/IsNaN.md",
    "Simulink/Quick Insert/Logic and Bit Operations/LT.md",
    "Simulink/Quick Insert/Logic and Bit Operations/LTE.md",
    "Simulink/Quick Insert/Logic and Bit Operations/LessThanOrEqual.md",
    "Simulink/Quick Insert/Logic and Bit Operations/Less_Than.md",
    "Simulink/Quick Insert/Logic and Bit Operations/NotEqual.md",
    "HDL Coder/Commonly Used Blocks/Relational_Operator.md",
    "HDL Coder/HDL Floating Point Operations/Relational_Operator.md",
    "HDL Coder/Logic and Bit Operations/Relational_Operator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Perform specified relational operation on inputs"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Relational Operator block performs the specified relational operation on the input. The value you choose for the Relational operator parameter determines whether the block accepts one or two input signals."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "First input signal scalar | vector | matrix"),
    ("Port_2", "input", "Second input signal scalar | vector | matrix"),
    ("Port_1", "output", "Output signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals", "Variable-Size Signals", "Zero-Crossing Detection")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Relational operator", "Relational operator", "Relational operator", "value", "<="),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Enable zero-crossing detection", "toggle", "on"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Require all inputs to have the same data type", "Require all inputs to have the same data type", "Require all inputs to have same data type", "toggle", "off"),
    ("Output data type", "Output data type", "Output data type", "value", "boolean"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Simplest"),
    ("Mode", "Mode", "Category of data to specify", "value", "Built in"),
    ("Data type override", "Data type override", "Specify data type override mode for this signal", "choice", "Inherit"),
    ("Signedness", "Signedness", "Signedness of fixed-point data", "choice", "Signed"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Scaling", "Scaling", "Method of scaling Integer", "value", None),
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
    # Relational operator：要填值或数据，取实例值或占位符
    _v = _get(values, "Relational operator")
    if _v in (None, ''):
        parts.append("Relational operator = <=")
    else:
        parts.append("Relational operator = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Enable zero-crossing detection = on")
    elif _on(_v):
        parts.append("Enable zero-crossing detection = on")
    else:
        parts.append("Enable zero-crossing detection = off")
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Require all inputs to have the same data type：开关量，if/else 分支
    _v = _get(values, "Require all inputs to have the same data type")
    if _v is None:
        parts.append("Require all inputs to have same data type = off")
    elif _on(_v):
        parts.append("Require all inputs to have same data type = on")
    else:
        parts.append("Require all inputs to have same data type = off")
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Output data type = boolean")
    else:
        parts.append("Output data type = " + _one(_v))
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Simplest")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("Category of data to specify = Built in")
    else:
        parts.append("Category of data to specify = " + _one(_v))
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
        parts.append("Signedness of fixed-point data = Signed")
    elif _same(_v, "Signed"):
        parts.append("Signedness of fixed-point data = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("Signedness of fixed-point data = Unsigned")
    else:
        parts.append("Signedness of fixed-point data = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of the word that holds the quantized integer = 16")
    else:
        parts.append("Bit size of the word that holds the quantized integer = " + _one(_v))
    # Scaling：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling")
    if _v not in (None, ''):
        parts.append("Method of scaling Integer = " + _one(_v))

