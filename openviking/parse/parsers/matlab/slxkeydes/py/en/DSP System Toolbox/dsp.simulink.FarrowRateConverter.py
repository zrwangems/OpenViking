# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Operations/Farrow_Rate_Converter.md
"""块描述：dsp.simulink.FarrowRateConverter（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.FarrowRateConverter"
TITLE = "Farrow Rate Converter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Farrow_Rate_Converter.md",
    "DSP System Toolbox/Filtering/Multirate Filters/Farrow_Rate_Converter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Polynomial sample-rate converter with arbitrary conversion factor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Farrow Rate Converter block converts the sample rate of an input signal using polynomial-fit sample-rate conversion. Polynomial-based filters are efficient at implementing fractional sample rate conversion."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix"),
    ("Port_1", "output", "Rate converted signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample rate of input signal (Hz)", "Sample rate of input signal (Hz)", "Sample rate of input signal in", "value", "Hz 48e3"),
    ("Sample rate of output signal (Hz)", "Sample rate of output signal (Hz)", "Sample rate of output signal in", "value", "Hz 96e3"),
    ("Tolerance for output sample rate", "Tolerance for output sample rate", "Maximum tolerance for output sample rate", "value", "0"),
    ("Filter Specification method", "Filter Specification method", "Method for specifying filter coefficients", "choice", "Polynomial order"),
    ("Coefficients", "Coefficients", "Filter polynomial coefficients", "value", "[-1 1; 1 0]"),
    ("Polynomial order", "Polynomial order", "Order of", "value", "Lagrange-interpolation-filter polynomial 3"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "toggle", "on"),
    ("View Filter Response", "View Filter Response", "View filter response button", "action", None),
    ("View Info", "View Info", "View info button", "action", None),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
    ("Rounding mode", "Rounding mode", "Rounding mode", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Fractional Delay", "Fractional Delay", "Data type of fractional delay", "choice", "fixdt(0,8)"),
    ("Multiplicand", "Multiplicand", "Data type of multiplicand", "choice", "fixdt(1,16,13)"),
    ("Output", "Output", "Data type of output", "choice", "Inherit: Same word length as input"),
    ("Output Minimum", "Output Minimum", "Minimum value that the block can output", "value", "[]"),
    ("Output Maximum", "Output Maximum", "Maximum value that the block can output", "value", "[]"),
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
    # Sample rate of input signal (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate of input signal (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of input signal in = Hz 48e3")
    else:
        parts.append("Sample rate of input signal in = " + _one(_v))
    # Sample rate of output signal (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate of output signal (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of output signal in = Hz 96e3")
    else:
        parts.append("Sample rate of output signal in = " + _one(_v))
    # Tolerance for output sample rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Tolerance for output sample rate")
    if _v in (None, ''):
        parts.append("Maximum tolerance for output sample rate = 0")
    else:
        parts.append("Maximum tolerance for output sample rate = " + _one(_v))
    # Filter Specification method：选择量，按文档取值分支
    _v = _get(values, "Filter Specification method")
    if _v is None:
        parts.append("Method for specifying filter coefficients = Polynomial order")
    elif _same(_v, "Polynomial order"):
        parts.append("Method for specifying filter coefficients = Polynomial order")
    elif _same(_v, "Coefficients"):
        parts.append("Method for specifying filter coefficients = Coefficients")
    else:
        parts.append("Method for specifying filter coefficients = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("Filter polynomial coefficients = [-1 1; 1 0]")
    else:
        parts.append("Filter polynomial coefficients = " + _one(_v))
    # Polynomial order：要填值或数据，取实例值或占位符
    _v = _get(values, "Polynomial order")
    if _v in (None, ''):
        parts.append("Order of = Lagrange-interpolation-filter polynomial 3")
    else:
        parts.append("Order of = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("Allow arbitrary frame length for fixed-size input signals = on")
    elif _on(_v):
        parts.append("Allow arbitrary frame length for fixed-size input signals = on")
    else:
        parts.append("Allow arbitrary frame length for fixed-size input signals = off")
    # View Filter Response：按钮型，只有帮助说明
    parts.append("View filter response")
    # View Info：按钮型，只有帮助说明
    parts.append("View info")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("Rounding mode = Floor")
    elif _same(_v, "Floor"):
        parts.append("Rounding mode = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("Rounding mode = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("Rounding mode = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("Rounding mode = Nearest")
    elif _same(_v, "Round"):
        parts.append("Rounding mode = Round")
    elif _same(_v, "Zero"):
        parts.append("Rounding mode = Zero")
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
    # Fractional Delay：选择量，按文档取值分支
    _v = _get(values, "Fractional Delay")
    if _v is None:
        parts.append("Data type of fractional delay = fixdt(0,8)")
    elif _same(_v, "fixdt(0,8)"):
        parts.append("Data type of fractional delay = fixdt(0,8)")
    elif _same(_v, "fixdt(0,16)"):
        parts.append("Data type of fractional delay = fixdt(0,16)")
    else:
        parts.append("Data type of fractional delay = " + _one(_v))
    # Multiplicand：选择量，按文档取值分支
    _v = _get(values, "Multiplicand")
    if _v is None:
        parts.append("Data type of multiplicand = fixdt(1,16,13)")
    elif _same(_v, "fixdt(1,16,13)"):
        parts.append("Data type of multiplicand = fixdt(1,16,13)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Data type of multiplicand = fixdt(1,16,0)")
    else:
        parts.append("Data type of multiplicand = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Data type of output = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("Data type of output = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Data type of output = Inherit: Same as accumulator")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Data type of output = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Data type of output = fixdt(1,16,0)")
    else:
        parts.append("Data type of output = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("Minimum value that the block can output = []")
    else:
        parts.append("Minimum value that the block can output = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("Maximum value that the block can output = []")
    else:
        parts.append("Maximum value that the block can output = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

