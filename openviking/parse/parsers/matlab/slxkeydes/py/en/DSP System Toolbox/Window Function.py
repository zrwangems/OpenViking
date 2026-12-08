# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Operations/Window_Function.md
"""块描述：Window Function（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Window Function"
TITLE = "Window Function"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Window_Function.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute and apply window to input signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Window Function block has three modes of operation that enable you to apply a window, or compute a window, or compute and apply a window to an input signal. You can select the mode via the Operation parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal vector | matrix | N -D array"),
    ("Out", "output", "Output vector | matrix | N -D array"),
    ("Win", "output", "Window output vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operation", "Operation", "Modes of operation", "choice", "Apply window to input"),
    ("Window type", "Window type", "Type of window", "choice", "Hamming"),
    ("Sampling", "Sampling", "Type of sampling", "choice", "Symmetric"),
    ("Sample mode", "Sample mode", "Sample mode", "choice", "Continuous"),
    ("Sample time", "Sample time", "Sample time", "value", "1"),
    ("Window length", "Window length", "Length of window", "value", "64"),
    ("Stopband attenuation in dB", "Stopband attenuation in dB", "Stopband attenuation in dB", "value", "50"),
    ("Beta", "Beta", "Kaiser window β parameter", "value", "10"),
    ("Number of sidelobes", "Number of sidelobes", "Number of sidelobes", "value", "4"),
    ("Maximum sidelobe level relative to mainlobe (dB)", "Maximum sidelobe level relative to mainlobe (dB)", "Maximum sidelobe level relative to mainlobe", "value", "-30"),
    ("Window function name", "Window function name", "Window function name", "value", "hamming"),
    ("Specify additional arguments to the hamming function", "Specify additional arguments to the hamming function", "Specify additional arguments to the window function", "toggle", "off"),
    ("Cell array of additional arguments", "Cell array of additional arguments", "Additional arguments", "value", "（'symmetric'）"),
    ("Window data type", "Window data type", "Window data type", "choice", "double"),
    ("Signed", "Signed", "Window output is signed", "toggle", "on"),
    ("Word length", "Word length", "Word length", "value", "16"),
    ("User-defined data type (e.g. sfix(16), float('single))", "User-defined data type (e.g. sfix(16), float('single))", "user-defined data type", "choice", "sfix(16)"),
    ("Set fraction length in output to", "Set fraction length in output to", "Scaling of fixed-point window data type", "choice", "Best precision"),
    ("Fraction length", "Fraction length", "User-defined fraction length", "value", "15"),
    ("Rounding mode", "Rounding mode", "Rounding mode", "value", "Floor"),
    ("Overflow mode", "Overflow mode", "Overflow mode", "choice", "Wrap"),
    ("Window", "Window", "Window data type", "choice", "Same word length as input"),
    ("Product output", "Product output", "Product output data type", "choice", "Inherit via internal rule"),
    ("Output", "Output", "Output data type", "choice", "Same as product output"),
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
    # Operation：选择量，按文档取值分支
    _v = _get(values, "Operation")
    if _v is None:
        parts.append("Modes of operation = Apply window to input")
    elif _same(_v, "Apply window to input"):
        parts.append("Modes of operation = Apply window to input")
    elif _same(_v, "Generate window"):
        parts.append("Modes of operation = Generate window")
    elif _same(_v, "Generate and apply window"):
        parts.append("Modes of operation = Generate and apply window")
    else:
        parts.append("Modes of operation = " + _one(_v))
    # Window type：选择量，按文档取值分支
    _v = _get(values, "Window type")
    if _v is None:
        parts.append("Type of window = Hamming")
    elif _same(_v, "Hamming"):
        parts.append("Type of window = Hamming")
    elif _same(_v, "Bartlett"):
        parts.append("Type of window = Bartlett")
    elif _same(_v, "Blackman"):
        parts.append("Type of window = Blackman")
    else:
        parts.append("Type of window = " + _one(_v))
    # Sampling：选择量，按文档取值分支
    _v = _get(values, "Sampling")
    if _v is None:
        parts.append("Type of sampling = Symmetric")
    elif _same(_v, "Symmetric"):
        parts.append("Type of sampling = Symmetric")
    elif _same(_v, "Periodic"):
        parts.append("Type of sampling = Periodic")
    else:
        parts.append("Type of sampling = " + _one(_v))
    # Sample mode：选择量，按文档取值分支
    _v = _get(values, "Sample mode")
    if _v is None:
        parts.append("Sample mode = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("Sample mode = Continuous")
    elif _same(_v, "Discrete"):
        parts.append("Sample mode = Discrete")
    else:
        parts.append("Sample mode = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = 1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("Length of window = 64")
    else:
        parts.append("Length of window = " + _one(_v))
    # Stopband attenuation in dB：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation in dB")
    if _v in (None, ''):
        parts.append("Stopband attenuation in dB = 50")
    else:
        parts.append("Stopband attenuation in dB = " + _one(_v))
    # Beta：要填值或数据，取实例值或占位符
    _v = _get(values, "Beta")
    if _v in (None, ''):
        parts.append("Kaiser window β parameter = 10")
    else:
        parts.append("Kaiser window β parameter = " + _one(_v))
    # Number of sidelobes：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sidelobes")
    if _v in (None, ''):
        parts.append("Number of sidelobes = 4")
    else:
        parts.append("Number of sidelobes = " + _one(_v))
    # Maximum sidelobe level relative to mainlobe (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum sidelobe level relative to mainlobe (dB)")
    if _v in (None, ''):
        parts.append("Maximum sidelobe level relative to mainlobe = -30")
    else:
        parts.append("Maximum sidelobe level relative to mainlobe = " + _one(_v))
    # Window function name：要填值或数据，取实例值或占位符
    _v = _get(values, "Window function name")
    if _v in (None, ''):
        parts.append("Window function name = hamming")
    else:
        parts.append("Window function name = " + _one(_v))
    # Specify additional arguments to the hamming function：开关量，if/else 分支
    _v = _get(values, "Specify additional arguments to the hamming function")
    if _v is None:
        parts.append("Specify additional arguments to the window function = off")
    elif _on(_v):
        parts.append("Specify additional arguments to the window function = on")
    else:
        parts.append("Specify additional arguments to the window function = off")
    # Cell array of additional arguments：要填值或数据，取实例值或占位符
    _v = _get(values, "Cell array of additional arguments")
    if _v in (None, ''):
        parts.append("Additional arguments = （'symmetric'）")
    else:
        parts.append("Additional arguments = " + _one(_v))
    # Window data type：选择量，按文档取值分支
    _v = _get(values, "Window data type")
    if _v is None:
        parts.append("Window data type = double")
    elif _same(_v, "double"):
        parts.append("Window data type = double")
    elif _same(_v, "single"):
        parts.append("Window data type = single")
    elif _same(_v, "Fixed-point"):
        parts.append("Window data type = Fixed-point")
    elif _same(_v, "User-defined"):
        parts.append("Window data type = User-defined")
    elif _same(_v, "Inherit via back propagation"):
        parts.append("Window data type = Inherit via back propagation")
    else:
        parts.append("Window data type = " + _one(_v))
    # Signed：开关量，if/else 分支
    _v = _get(values, "Signed")
    if _v is None:
        parts.append("Window output is signed = on")
    elif _on(_v):
        parts.append("Window output is signed = on")
    else:
        parts.append("Window output is signed = off")
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Word length = 16")
    else:
        parts.append("Word length = " + _one(_v))
    # User-defined data type (e.g. sfix(16), float('single))：选择量，按文档取值分支
    _v = _get(values, "User-defined data type (e.g. sfix(16), float('single))")
    if _v is None:
        parts.append("user-defined data type = sfix(16)")
    elif _same(_v, "sfix(16)"):
        parts.append("user-defined data type = sfix(16)")
    elif _same(_v, "built-in data type"):
        parts.append("user-defined data type = built-in data type")
    elif _same(_v, "fixed-point data type"):
        parts.append("user-defined data type = fixed-point data type")
    else:
        parts.append("user-defined data type = " + _one(_v))
    # Set fraction length in output to：选择量，按文档取值分支
    _v = _get(values, "Set fraction length in output to")
    if _v is None:
        parts.append("Scaling of fixed-point window data type = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("Scaling of fixed-point window data type = Best precision")
    elif _same(_v, "User-defined"):
        parts.append("Scaling of fixed-point window data type = User-defined")
    else:
        parts.append("Scaling of fixed-point window data type = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("User-defined fraction length = 15")
    else:
        parts.append("User-defined fraction length = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode = Floor")
    else:
        parts.append("Rounding mode = " + _one(_v))
    # Overflow mode：选择量，按文档取值分支
    _v = _get(values, "Overflow mode")
    if _v is None:
        parts.append("Overflow mode = Wrap")
    elif _same(_v, "Wrap"):
        parts.append("Overflow mode = Wrap")
    elif _same(_v, "Saturate"):
        parts.append("Overflow mode = Saturate")
    else:
        parts.append("Overflow mode = " + _one(_v))
    # Window：选择量，按文档取值分支
    _v = _get(values, "Window")
    if _v is None:
        parts.append("Window data type = Same word length as input")
    elif _same(_v, "Same word length as input"):
        parts.append("Window data type = Same word length as input")
    elif _same(_v, "Specify word length"):
        parts.append("Window data type = Specify word length")
    elif _same(_v, "Binary point scaling"):
        parts.append("Window data type = Binary point scaling")
    elif _same(_v, "Slope and bias scaling"):
        parts.append("Window data type = Slope and bias scaling")
    else:
        parts.append("Window data type = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output data type = Inherit via internal rule")
    elif _same(_v, "Inherit via internal rule"):
        parts.append("Product output data type = Inherit via internal rule")
    elif _same(_v, "Same as input"):
        parts.append("Product output data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Product output data type = Binary point scaling")
    elif _same(_v, "Slope and bias scaling"):
        parts.append("Product output data type = Slope and bias scaling")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output data type = Same as product output")
    elif _same(_v, "Same as product output"):
        parts.append("Output data type = Same as product output")
    elif _same(_v, "Same as input"):
        parts.append("Output data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Output data type = Binary point scaling")
    elif _same(_v, "Slope and bias scaling"):
        parts.append("Output data type = Slope and bias scaling")
    else:
        parts.append("Output data type = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

