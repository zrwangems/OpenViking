# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP HDL Toolbox/Filtering/LMS_Filter.md
"""块描述：LMS Filter（DSP HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LMS Filter"
TITLE = "LMS Filter"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/LMS_Filter.md",
    "DSP System Toolbox HDL Support/Filtering/LMS_Filter.md",
    "DSP System Toolbox/Filtering/Adaptive Filters/LMS_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute output, error, and weights using least mean squares (LMS) adaptive algorithm"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The LMS Filter block can implement an adaptive FIR filter by using five different algorithms."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Input signal scalar | column vector"),
    ("Desired", "input", "Desired signal scalar | column vector"),
    ("Step-size", "input", "Step-size scalar"),
    ("Adapt", "input", "Update filter weights scalar"),
    ("Reset", "input", "Reset filter weights scalar"),
    ("Output", "output", "Estimate of desired signal scalar | column vector"),
    ("Error", "output", "Error between output and desired signals scalar | column vector"),
    ("Wts", "output", "Filter weights scalar | column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Algorithm", "Algorithm", "Select algorithm", "choice", "LMS"),
    ("Filter length", "Filter length", "Filter length", "value", "32"),
    ("Specify step size via", "Specify step size via", "Specify step size via", "choice", "Dialog"),
    ("Step size (mu)", "Step size (mu)", "Step size", "value", "0.1"),
    ("Leakage factor (0 to 1)", "Leakage factor (0 to 1)", "Leakage factor", "value", "1.0"),
    ("Initial value of filter weights", "Initial value of filter weights", "Initial value of filter weights", "value", "0"),
    ("Adapt port", "Adapt port", "Enable Adapt port", "toggle", "off"),
    ("Reset port", "Reset port", "Reset port", "choice", "None"),
    ("Output filter weights", "Output filter weights", "Output filter weights", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "Method of rounding operation", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Parameters", "Parameters", "Parameters", "choice", "Same word length as first input"),
    ("Weights", "Weights", "Word and fraction length of filter weights", "choice", "Same as first input"),
    ("Product and quotient", "Product and quotient", "Word and fraction length of product and quotient", "choice", "Same as first input"),
    ("Accumulator", "Accumulator", "Word and fraction lengths of accumulators", "choice", "Same as first input"),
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
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("Select algorithm = LMS")
    elif _same(_v, "LMS"):
        parts.append("Select algorithm = LMS")
    elif _same(_v, "Normalized LMS"):
        parts.append("Select algorithm = Normalized LMS")
    elif _same(_v, "Sign-Error LMS"):
        parts.append("Select algorithm = Sign-Error LMS")
    elif _same(_v, "Sign-Data LMS"):
        parts.append("Select algorithm = Sign-Data LMS")
    elif _same(_v, "Sign-Sign LMS"):
        parts.append("Select algorithm = Sign-Sign LMS")
    else:
        parts.append("Select algorithm = " + _one(_v))
    # Filter length：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter length")
    if _v in (None, ''):
        parts.append("Filter length = 32")
    else:
        parts.append("Filter length = " + _one(_v))
    # Specify step size via：选择量，按文档取值分支
    _v = _get(values, "Specify step size via")
    if _v is None:
        parts.append("Specify step size via = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Specify step size via = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Specify step size via = Input port")
    else:
        parts.append("Specify step size via = " + _one(_v))
    # Step size (mu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step size (mu)")
    if _v in (None, ''):
        parts.append("Step size = 0.1")
    else:
        parts.append("Step size = " + _one(_v))
    # Leakage factor (0 to 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Leakage factor (0 to 1)")
    if _v in (None, ''):
        parts.append("Leakage factor = 1.0")
    else:
        parts.append("Leakage factor = " + _one(_v))
    # Initial value of filter weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value of filter weights")
    if _v in (None, ''):
        parts.append("Initial value of filter weights = 0")
    else:
        parts.append("Initial value of filter weights = " + _one(_v))
    # Adapt port：开关量，if/else 分支
    _v = _get(values, "Adapt port")
    if _v is None:
        parts.append("Enable Adapt port = off")
    elif _on(_v):
        parts.append("Enable Adapt port = on")
    else:
        parts.append("Enable Adapt port = off")
    # Reset port：选择量，按文档取值分支
    _v = _get(values, "Reset port")
    if _v is None:
        parts.append("Reset port = None")
    elif _same(_v, "None"):
        parts.append("Reset port = None")
    elif _same(_v, "Rising edge"):
        parts.append("Reset port = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Reset port = Falling edge")
    elif _same(_v, "Either edge"):
        parts.append("Reset port = Either edge")
    elif _same(_v, "Non-zero sample"):
        parts.append("Reset port = Non-zero sample")
    else:
        parts.append("Reset port = " + _one(_v))
    # Output filter weights：开关量，if/else 分支
    _v = _get(values, "Output filter weights")
    if _v is None:
        parts.append("Output filter weights = on")
    elif _on(_v):
        parts.append("Output filter weights = on")
    else:
        parts.append("Output filter weights = off")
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
    # Parameters：选择量，按文档取值分支
    _v = _get(values, "Parameters")
    if _v is None:
        parts.append("Parameters = Same word length as first input")
    elif _same(_v, "Same word length as first input"):
        parts.append("Parameters = Same word length as first input")
    elif _same(_v, "Specify word length"):
        parts.append("Parameters = Specify word length")
    elif _same(_v, "Binary point scaling"):
        parts.append("Parameters = Binary point scaling")
    else:
        parts.append("Parameters = " + _one(_v))
    # Weights：选择量，按文档取值分支
    _v = _get(values, "Weights")
    if _v is None:
        parts.append("Word and fraction length of filter weights = Same as first input")
    elif _same(_v, "Same as first input"):
        parts.append("Word and fraction length of filter weights = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Word and fraction length of filter weights = Binary point scaling")
    else:
        parts.append("Word and fraction length of filter weights = " + _one(_v))
    # Product and quotient：选择量，按文档取值分支
    _v = _get(values, "Product and quotient")
    if _v is None:
        parts.append("Word and fraction length of product and quotient = Same as first input")
    elif _same(_v, "Same as first input"):
        parts.append("Word and fraction length of product and quotient = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Word and fraction length of product and quotient = Binary point scaling")
    else:
        parts.append("Word and fraction length of product and quotient = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Word and fraction lengths of accumulators = Same as first input")
    elif _same(_v, "Same as first input"):
        parts.append("Word and fraction lengths of accumulators = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Word and fraction lengths of accumulators = Binary point scaling")
    else:
        parts.append("Word and fraction lengths of accumulators = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

