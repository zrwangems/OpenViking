# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Signal Attributes/Data_Type_Propagation.md
"""块描述：Data Type Propagation（Simulink，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Data Type Propagation"
TITLE = "Data Type Propagation"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Signal Attributes/Data_Type_Propagation.md",
    "HDL Coder/Signal Attributes/Data_Type_Propagation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Set data type and scaling of propagated signal based on information from reference signals"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Data Type Propagation block allows you to control the data type and scaling of signals in your model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ref1", "input", "First reference signal scalar | vector | matrix | N-D array"),
    ("Ref2", "input", "Second reference signal scalar | vector | matrix | N-D array"),
    ("Prop", "input", "Propagated data type and scaling data type and scaling"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("1. Propagated data type", "1. Propagated data type", "Mode of specifying propagated data type", "choice", "Inherit via propagation rule"),
    ("1.1. Propagated data type (e.g. fixdt(1,16), fixdt('single'))", "1.1. Propagated data type (e.g. fixdt(1,16), fixdt('single'))", "Propagated data type", "choice", "fixdt(1,16)"),
    ("1.1 If any reference input is double, output is", "1.1 If any reference input is double, output is", "Output data type when a reference input is double", "choice", "double"),
    ("1.2 If any reference input is single, output is", "1.2 If any reference input is single, output is", "Output data type when a reference input is single", "choice", "single"),
    ("1.3 Is-Signed", "1.3 Is-Signed", "Signedness of propagated data type IsSigned1 or", "choice", "IsSigned2"),
    ("1.4.1 Number-of-bits: Base", "1.4.1 Number-of-bits: Base", "Number of bits for the base of the propagated data type max([NumBits1", "choice", "NumBits2])"),
    ("1.4.2 Number-of-bits: Multiplicative adjustment", "1.4.2 Number-of-bits: Multiplicative adjustment", "Number of bits for multiplicative adjustment of propagated data type", "value", "1"),
    ("1.4.3 Number-of-bits: Additive adjustment", "1.4.3 Number-of-bits: Additive adjustment", "Number of bits for additive adjustment of propagated data type", "value", "0"),
    ("1.4.4 Number-of-bits: Allowable final values", "1.4.4 Number-of-bits: Allowable final values", "Allowable number of bits in propagated data type", "value", "'-1'"),
    ("2. Propagated scaling", "2. Propagated scaling", "Propagated scaling mode", "choice", "Inherit via propagation rule"),
    ("2.1. Propagated scaling (Slope, e.g. 2^-9 or [Slope Bias], e.g. [1.25 3])", "2.1. Propagated scaling (Slope, e.g. 2^-9 or [Slope Bias], e.g. [1.25 3])", "Slope or slope and bias", "choice", "2^-10"),
    ("2.1. Values used to determine best precision scaling", "2.1. Values used to determine best precision scaling", "Values to constrain precision [5 -7]", "value", None),
    ("2.1.1. Slope: Base", "2.1.1. Slope: Base", "Slope for base of the propagated data type min([Slope1", "value", "Slope2])"),
    ("2.1.2. Slope: Multiplicative adjustment", "2.1.2. Slope: Multiplicative adjustment", "Slope of multiplicative adjustment of propagated data type", "value", "1"),
    ("2.1.3. Slope: Additive adjustment", "2.1.3. Slope: Additive adjustment", "Slope of additive adjustment of propagated data type", "value", "0"),
    ("2.2.1. Bias: Base", "2.2.1. Bias: Base", "Base bias for Prop", "value", "Bias1"),
    ("2.2.2. Bias: Multiplicative adjustment", "2.2.2. Bias: Multiplicative adjustment", "Multiplicative bias for propagated data type", "value", "1"),
    ("2.3.2. Bias: Additive adjustment", "2.3.2. Bias: Additive adjustment", "Additive bias for propagated data type", "value", "0"),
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
    # 1. Propagated data type：选择量，按文档取值分支
    _v = _get(values, "1. Propagated data type")
    if _v is None:
        parts.append("Mode of specifying propagated data type = Inherit via propagation rule")
    elif _same(_v, "Inherit via propagation rule"):
        parts.append("Mode of specifying propagated data type = Inherit via propagation rule")
    elif _same(_v, "Specify via dialog"):
        parts.append("Mode of specifying propagated data type = Specify via dialog")
    else:
        parts.append("Mode of specifying propagated data type = " + _one(_v))
    # 1.1. Propagated data type (e.g. fixdt(1,16), fixdt('single'))：选择量，按文档取值分支
    _v = _get(values, "1.1. Propagated data type (e.g. fixdt(1,16), fixdt('single'))")
    if _v is None:
        parts.append("Propagated data type = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Propagated data type = fixdt(1,16)")
    elif _same(_v, "data type string"):
        parts.append("Propagated data type = data type string")
    else:
        parts.append("Propagated data type = " + _one(_v))
    # 1.1 If any reference input is double, output is：选择量，按文档取值分支
    _v = _get(values, "1.1 If any reference input is double, output is")
    if _v is None:
        parts.append("Output data type when a reference input is double = double")
    elif _same(_v, "double"):
        parts.append("Output data type when a reference input is double = double")
    elif _same(_v, "single"):
        parts.append("Output data type when a reference input is double = single")
    else:
        parts.append("Output data type when a reference input is double = " + _one(_v))
    # 1.2 If any reference input is single, output is：选择量，按文档取值分支
    _v = _get(values, "1.2 If any reference input is single, output is")
    if _v is None:
        parts.append("Output data type when a reference input is single = single")
    elif _same(_v, "single"):
        parts.append("Output data type when a reference input is single = single")
    elif _same(_v, "double"):
        parts.append("Output data type when a reference input is single = double")
    else:
        parts.append("Output data type when a reference input is single = " + _one(_v))
    # 1.3 Is-Signed：选择量，按文档取值分支
    _v = _get(values, "1.3 Is-Signed")
    if _v is None:
        parts.append("Signedness of propagated data type IsSigned1 or = IsSigned2")
    elif _same(_v, "IsSigned2"):
        parts.append("Signedness of propagated data type IsSigned1 or = IsSigned2")
    elif _same(_v, "IsSigned1"):
        parts.append("Signedness of propagated data type IsSigned1 or = IsSigned1")
    elif _same(_v, "TRUE"):
        parts.append("Signedness of propagated data type IsSigned1 or = TRUE")
    elif _same(_v, "FALSE"):
        parts.append("Signedness of propagated data type IsSigned1 or = FALSE")
    else:
        parts.append("Signedness of propagated data type IsSigned1 or = " + _one(_v))
    # 1.4.1 Number-of-bits: Base：选择量，按文档取值分支
    _v = _get(values, "1.4.1 Number-of-bits: Base")
    if _v is None:
        parts.append("Number of bits for the base of the propagated data type max([NumBits1 = NumBits2])")
    elif _same(_v, "NumBits2])"):
        parts.append("Number of bits for the base of the propagated data type max([NumBits1 = NumBits2])")
    elif _same(_v, "NumBits1"):
        parts.append("Number of bits for the base of the propagated data type max([NumBits1 = NumBits1")
    elif _same(_v, "NumBits2"):
        parts.append("Number of bits for the base of the propagated data type max([NumBits1 = NumBits2")
    elif _same(_v, "min([NumBits1 NumBits2])"):
        parts.append("Number of bits for the base of the propagated data type max([NumBits1 = min([NumBits1 NumBits2])")
    elif _same(_v, "NumBits1+NumBits2"):
        parts.append("Number of bits for the base of the propagated data type max([NumBits1 = NumBits1+NumBits2")
    else:
        parts.append("Number of bits for the base of the propagated data type max([NumBits1 = " + _one(_v))
    # 1.4.2 Number-of-bits: Multiplicative adjustment：要填值或数据，取实例值或占位符
    _v = _get(values, "1.4.2 Number-of-bits: Multiplicative adjustment")
    if _v in (None, ''):
        parts.append("Number of bits for multiplicative adjustment of propagated data type = 1")
    else:
        parts.append("Number of bits for multiplicative adjustment of propagated data type = " + _one(_v))
    # 1.4.3 Number-of-bits: Additive adjustment：要填值或数据，取实例值或占位符
    _v = _get(values, "1.4.3 Number-of-bits: Additive adjustment")
    if _v in (None, ''):
        parts.append("Number of bits for additive adjustment of propagated data type = 0")
    else:
        parts.append("Number of bits for additive adjustment of propagated data type = " + _one(_v))
    # 1.4.4 Number-of-bits: Allowable final values：要填值或数据，取实例值或占位符
    _v = _get(values, "1.4.4 Number-of-bits: Allowable final values")
    if _v in (None, ''):
        parts.append("Allowable number of bits in propagated data type = '-1'")
    else:
        parts.append("Allowable number of bits in propagated data type = " + _one(_v))
    # 2. Propagated scaling：选择量，按文档取值分支
    _v = _get(values, "2. Propagated scaling")
    if _v is None:
        parts.append("Propagated scaling mode = Inherit via propagation rule")
    elif _same(_v, "Inherit via propagation rule"):
        parts.append("Propagated scaling mode = Inherit via propagation rule")
    elif _same(_v, "Specify via dialog"):
        parts.append("Propagated scaling mode = Specify via dialog")
    elif _same(_v, "Obtain via best precision"):
        parts.append("Propagated scaling mode = Obtain via best precision")
    else:
        parts.append("Propagated scaling mode = " + _one(_v))
    # 2.1. Propagated scaling (Slope, e.g. 2^-9 or [Slope Bias], e.g. [1.25 3])：选择量，按文档取值分支
    _v = _get(values, "2.1. Propagated scaling (Slope, e.g. 2^-9 or [Slope Bias], e.g. [1.25 3])")
    if _v is None:
        parts.append("Slope or slope and bias = 2^-10")
    elif _same(_v, "2^-10"):
        parts.append("Slope or slope and bias = 2^-10")
    elif _same(_v, "slope"):
        parts.append("Slope or slope and bias = slope")
    elif _same(_v, "slope and bias in square brackets"):
        parts.append("Slope or slope and bias = slope and bias in square brackets")
    else:
        parts.append("Slope or slope and bias = " + _one(_v))
    # 2.1. Values used to determine best precision scaling：要填值或数据，取实例值或占位符
    _v = _get(values, "2.1. Values used to determine best precision scaling")
    if _v not in (None, ''):
        parts.append("Values to constrain precision [5 -7] = " + _one(_v))
    # 2.1.1. Slope: Base：要填值或数据，取实例值或占位符
    _v = _get(values, "2.1.1. Slope: Base")
    if _v in (None, ''):
        parts.append("Slope for base of the propagated data type min([Slope1 = Slope2])")
    else:
        parts.append("Slope for base of the propagated data type min([Slope1 = " + _one(_v))
    # 2.1.2. Slope: Multiplicative adjustment：要填值或数据，取实例值或占位符
    _v = _get(values, "2.1.2. Slope: Multiplicative adjustment")
    if _v in (None, ''):
        parts.append("Slope of multiplicative adjustment of propagated data type = 1")
    else:
        parts.append("Slope of multiplicative adjustment of propagated data type = " + _one(_v))
    # 2.1.3. Slope: Additive adjustment：要填值或数据，取实例值或占位符
    _v = _get(values, "2.1.3. Slope: Additive adjustment")
    if _v in (None, ''):
        parts.append("Slope of additive adjustment of propagated data type = 0")
    else:
        parts.append("Slope of additive adjustment of propagated data type = " + _one(_v))
    # 2.2.1. Bias: Base：要填值或数据，取实例值或占位符
    _v = _get(values, "2.2.1. Bias: Base")
    if _v in (None, ''):
        parts.append("Base bias for Prop = Bias1")
    else:
        parts.append("Base bias for Prop = " + _one(_v))
    # 2.2.2. Bias: Multiplicative adjustment：要填值或数据，取实例值或占位符
    _v = _get(values, "2.2.2. Bias: Multiplicative adjustment")
    if _v in (None, ''):
        parts.append("Multiplicative bias for propagated data type = 1")
    else:
        parts.append("Multiplicative bias for propagated data type = " + _one(_v))
    # 2.3.2. Bias: Additive adjustment：要填值或数据，取实例值或占位符
    _v = _get(values, "2.3.2. Bias: Additive adjustment")
    if _v in (None, ''):
        parts.append("Additive bias for propagated data type = 0")
    else:
        parts.append("Additive bias for propagated data type = " + _one(_v))

