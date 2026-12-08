# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Discrete/Discrete_FIR_Filter.md
"""块描述：DiscreteFir（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DiscreteFir"
TITLE = "Discrete FIR Filter"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Discrete/Discrete_FIR_Filter.md",
    "DSP System Toolbox/Filtering/Filter Implementations/Discrete_FIR_Filter.md",
    "HDL Coder/Discrete/Discrete_FIR_Filter.md",
    "HDL Coder/HDL Floating Point Operations/Discrete_FIR_Filter.md",
    "DSP System Toolbox HDL Support/Filtering/Discrete_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model FIR filters"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Discrete FIR Filter block independently filters each channel of the input signal with the specified digital FIR filter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal scalar | vector | matrix"),
    ("Num", "input", "Filter coefficients scalar | vector"),
    ("External reset", "input", "External reset signal scalar"),
    ("⎍", "input", "Enable signal scalar"),
    ("Port_1", "output", "Filtered output signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "Source of coefficients", "choice", "Dialog parameters"),
    ("Filter structure", "Filter structure", "Filter structure", "choice", "Direct form"),
    ("Coefficients", "Coefficients", "Filter coefficients", "value", "[0.5 0.5]"),
    ("Input processing", "Input processing", "Sample- or frame-based processing Elements as channels", "choice", "(sample based)"),
    ("Initial states", "Initial states", "Initial conditions of filter states", "value", "0"),
    ("Show enable port", "Show enable port", "Create enable port", "toggle", "off"),
    ("External reset", "External reset", "External state reset", "choice", "None"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("View Filter Response", "View Filter Response", "View filter response button", "action", None),
    ("Tap sum", "Tap sum", "Tap sum data type", "value", "Inherit: Same as input"),
    ("Coefficients minimum", "Coefficients minimum", "Minimum value of coefficients", "value", "[]"),
    ("Coefficients maximum", "Coefficients maximum", "Maximum value of coefficients", "value", "[]"),
    ("Product output", "Product output", "Product output data type", "value", "Inherit: Inherit via internal rule"),
    ("Accumulator", "Accumulator", "Accumulator data type", "value", "Inherit: Inherit via internal rule"),
    ("State", "State", "State data type", "value", "Inherit: Same as accumulator"),
    ("Output", "Output", "Output data type", "value", "Inherit: Same as accumulator"),
    ("Output minimum", "Output minimum", "Minimum output value for range checking", "value", "[]"),
    ("Output maximum", "Output maximum", "Maximum output value for range checking", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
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
        parts.append("Source of coefficients = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("Source of coefficients = Dialog parameters")
    elif _same(_v, "Input port"):
        parts.append("Source of coefficients = Input port")
    else:
        parts.append("Source of coefficients = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("Filter structure = Direct form")
    elif _same(_v, "Direct form"):
        parts.append("Filter structure = Direct form")
    elif _same(_v, "Direct form symmetric"):
        parts.append("Filter structure = Direct form symmetric")
    elif _same(_v, "Direct form antisymmetric"):
        parts.append("Filter structure = Direct form antisymmetric")
    elif _same(_v, "Direct form transposed"):
        parts.append("Filter structure = Direct form transposed")
    elif _same(_v, "Lattice MA"):
        parts.append("Filter structure = Lattice MA")
    else:
        parts.append("Filter structure = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("Filter coefficients = [0.5 0.5]")
    else:
        parts.append("Filter coefficients = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Sample- or frame-based processing Elements as channels = (sample based)")
    elif _same(_v, "(sample based)"):
        parts.append("Sample- or frame-based processing Elements as channels = (sample based)")
    elif _same(_v, "Columns as channels (frame based)"):
        parts.append("Sample- or frame-based processing Elements as channels = Columns as channels (frame based)")
    else:
        parts.append("Sample- or frame-based processing Elements as channels = " + _one(_v))
    # Initial states：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states")
    if _v in (None, ''):
        parts.append("Initial conditions of filter states = 0")
    else:
        parts.append("Initial conditions of filter states = " + _one(_v))
    # Show enable port：开关量，if/else 分支
    _v = _get(values, "Show enable port")
    if _v is None:
        parts.append("Create enable port = off")
    elif _on(_v):
        parts.append("Create enable port = on")
    else:
        parts.append("Create enable port = off")
    # External reset：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("External state reset = None")
    elif _same(_v, "None"):
        parts.append("External state reset = None")
    elif _same(_v, "Rising"):
        parts.append("External state reset = Rising")
    elif _same(_v, "Falling"):
        parts.append("External state reset = Falling")
    elif _same(_v, "Either"):
        parts.append("External state reset = Either")
    elif _same(_v, "Level"):
        parts.append("External state reset = Level")
    elif _same(_v, "Level hold"):
        parts.append("External state reset = Level hold")
    else:
        parts.append("External state reset = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("View filter response")
    # Tap sum：要填值或数据，取实例值或占位符
    _v = _get(values, "Tap sum")
    if _v in (None, ''):
        parts.append("Tap sum data type = Inherit: Same as input")
    else:
        parts.append("Tap sum data type = " + _one(_v))
    # Coefficients minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients minimum")
    if _v in (None, ''):
        parts.append("Minimum value of coefficients = []")
    else:
        parts.append("Minimum value of coefficients = " + _one(_v))
    # Coefficients maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients maximum")
    if _v in (None, ''):
        parts.append("Maximum value of coefficients = []")
    else:
        parts.append("Maximum value of coefficients = " + _one(_v))
    # Product output：要填值或数据，取实例值或占位符
    _v = _get(values, "Product output")
    if _v in (None, ''):
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Accumulator：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator")
    if _v in (None, ''):
        parts.append("Accumulator data type = Inherit: Inherit via internal rule")
    else:
        parts.append("Accumulator data type = " + _one(_v))
    # State：要填值或数据，取实例值或占位符
    _v = _get(values, "State")
    if _v in (None, ''):
        parts.append("State data type = Inherit: Same as accumulator")
    else:
        parts.append("State data type = " + _one(_v))
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: Same as accumulator")
    else:
        parts.append("Output data type = " + _one(_v))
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
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")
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

