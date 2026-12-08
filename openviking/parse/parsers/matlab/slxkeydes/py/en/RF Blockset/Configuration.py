# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Circuit Envelope/Utilities/Configuration.md
"""块描述：Configuration（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Configuration"
TITLE = "Configuration"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Utilities/Configuration.md",
    "SerDes Toolbox/Utilities/Configuration.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Define system simulation settings"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Configuration block to set the model conditions for a circuit envelope simulation. The block parameter defines RF and solver attributes."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Automatically select fundamental tones and harmonic order", "Automatically select fundamental tones and harmonic order", "Automatically select fundamental tones and harmonic order", "toggle", "on"),
    ("Fundamental tones", "Fundamental tones", "Fundamental tones of set of simulation frequency vector of positive integers in Hz", "value", None),
    ("Harmonic order", "Harmonic order", "Harmonic order for each fundamental tone vector of positive integers", "value", None),
    ("Total simulation frequencies: Computed at simulation time", "Total simulation frequencies: Computed at simulation time", "Displays number for simulation frequencies button", "action", None),
    ("Step size", "Step size", "Time step for fixed step solver configuration", "value", "1e-6"),
    ("Envelope bandwidth", "Envelope bandwidth", "Maximum simulated envelope bandwidth 1", "value", "MHz"),
    ("Simulate noise", "Simulate noise", "Globally enable or disable noise modeling", "toggle", "on"),
    ("Use default random number generator", "Use default random number generator", "Default pseudorandom noise stream for RF Blockset sources", "toggle", "on"),
    ("Noise seed", "Noise seed", "Seed of the independent pseudo random number stream", "value", "0"),
    ("Temperature", "Temperature", "Global noise temperature 290.0", "value", "K"),
    ("Samples per frame", "Samples per frame", "Number of samples in each channel of input signal to", "value", "Inport block 1"),
    ("Normalize Carrier Power", "Normalize Carrier Power", "Normalize power of carrier signal", "toggle", "on"),
    ("Enable input interpolation filter", "Enable input interpolation filter", "Automatic interpolation of lower rate baseband signal to higher rate RF signal", "toggle", "on"),
    ("Transient analysis", "Transient analysis", "Fixed-step solver of RF Blockset environment", "choice", "Auto"),
    ("Approximate transient as small signal", "Approximate transient as small signal", "Choose small subset of frequencies for transient small signal analysis", "toggle", "off"),
    ("Use all steady-state simulation frequencies for small signal analysis", "Use all steady-state simulation frequencies for small signal analysis", "Choose all steady-state simulation frequencies", "toggle", "on"),
    ("Small signal frequencies", "Small signal frequencies", "Frequencies for small signal transient simulation", "value", None),
    ("Populate Frequencies", "Populate Frequencies", "Tool to choose small signal transient frequencies button", "action", None),
    ("Relative tolerance", "Relative tolerance", "Relative newton tolerance for system variables", "value", "1e-3"),
    ("Absolute tolerance", "Absolute tolerance", "Absolute newton tolerance for system variables", "value", "1e-6"),
    ("Maximum iterations", "Maximum iterations", "Number iterations required for convergence", "value", "10"),
    ("Error estimation", "Error estimation", "Check for error of convergence in system variables 2-norm over all", "choice", "variables"),
    ("Restore Default Settings", "Restore Default Settings", "Restore newton solver to default values button", "action", None),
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
    # Automatically select fundamental tones and harmonic order：开关量，if/else 分支
    _v = _get(values, "Automatically select fundamental tones and harmonic order")
    if _v is None:
        parts.append("Automatically select fundamental tones and harmonic order = on")
    elif _on(_v):
        parts.append("Automatically select fundamental tones and harmonic order = on")
    else:
        parts.append("Automatically select fundamental tones and harmonic order = off")
    # Fundamental tones：要填值或数据，取实例值或占位符
    _v = _get(values, "Fundamental tones")
    if _v not in (None, ''):
        parts.append("Fundamental tones of set of simulation frequency vector of positive integers in Hz = " + _one(_v))
    # Harmonic order：要填值或数据，取实例值或占位符
    _v = _get(values, "Harmonic order")
    if _v not in (None, ''):
        parts.append("Harmonic order for each fundamental tone vector of positive integers = " + _one(_v))
    # Total simulation frequencies: Computed at simulation time：按钮型，只有帮助说明
    parts.append("Displays number for simulation frequencies")
    # Step size：要填值或数据，取实例值或占位符
    _v = _get(values, "Step size")
    if _v in (None, ''):
        parts.append("Time step for fixed step solver configuration = 1e-6")
    else:
        parts.append("Time step for fixed step solver configuration = " + _one(_v))
    # Envelope bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Envelope bandwidth")
    if _v in (None, ''):
        parts.append("Maximum simulated envelope bandwidth 1 = MHz")
    else:
        parts.append("Maximum simulated envelope bandwidth 1 = " + _one(_v))
    # Simulate noise：开关量，if/else 分支
    _v = _get(values, "Simulate noise")
    if _v is None:
        parts.append("Globally enable or disable noise modeling = on")
    elif _on(_v):
        parts.append("Globally enable or disable noise modeling = on")
    else:
        parts.append("Globally enable or disable noise modeling = off")
    # Use default random number generator：开关量，if/else 分支
    _v = _get(values, "Use default random number generator")
    if _v is None:
        parts.append("Default pseudorandom noise stream for RF Blockset sources = on")
    elif _on(_v):
        parts.append("Default pseudorandom noise stream for RF Blockset sources = on")
    else:
        parts.append("Default pseudorandom noise stream for RF Blockset sources = off")
    # Noise seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise seed")
    if _v in (None, ''):
        parts.append("Seed of the independent pseudo random number stream = 0")
    else:
        parts.append("Seed of the independent pseudo random number stream = " + _one(_v))
    # Temperature：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature")
    if _v in (None, ''):
        parts.append("Global noise temperature 290.0 = K")
    else:
        parts.append("Global noise temperature 290.0 = " + _one(_v))
    # Samples per frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per frame")
    if _v in (None, ''):
        parts.append("Number of samples in each channel of input signal to = Inport block 1")
    else:
        parts.append("Number of samples in each channel of input signal to = " + _one(_v))
    # Normalize Carrier Power：开关量，if/else 分支
    _v = _get(values, "Normalize Carrier Power")
    if _v is None:
        parts.append("Normalize power of carrier signal = on")
    elif _on(_v):
        parts.append("Normalize power of carrier signal = on")
    else:
        parts.append("Normalize power of carrier signal = off")
    # Enable input interpolation filter：开关量，if/else 分支
    _v = _get(values, "Enable input interpolation filter")
    if _v is None:
        parts.append("Automatic interpolation of lower rate baseband signal to higher rate RF signal = on")
    elif _on(_v):
        parts.append("Automatic interpolation of lower rate baseband signal to higher rate RF signal = on")
    else:
        parts.append("Automatic interpolation of lower rate baseband signal to higher rate RF signal = off")
    # Transient analysis：选择量，按文档取值分支
    _v = _get(values, "Transient analysis")
    if _v is None:
        parts.append("Fixed-step solver of RF Blockset environment = Auto")
    elif _same(_v, "Auto"):
        parts.append("Fixed-step solver of RF Blockset environment = Auto")
    elif _same(_v, "NDF2"):
        parts.append("Fixed-step solver of RF Blockset environment = NDF2")
    elif _same(_v, "Trapezoidal Rule"):
        parts.append("Fixed-step solver of RF Blockset environment = Trapezoidal Rule")
    elif _same(_v, "Backward Euler"):
        parts.append("Fixed-step solver of RF Blockset environment = Backward Euler")
    else:
        parts.append("Fixed-step solver of RF Blockset environment = " + _one(_v))
    # Approximate transient as small signal：开关量，if/else 分支
    _v = _get(values, "Approximate transient as small signal")
    if _v is None:
        parts.append("Choose small subset of frequencies for transient small signal analysis = off")
    elif _on(_v):
        parts.append("Choose small subset of frequencies for transient small signal analysis = on")
    else:
        parts.append("Choose small subset of frequencies for transient small signal analysis = off")
    # Use all steady-state simulation frequencies for small signal analysis：开关量，if/else 分支
    _v = _get(values, "Use all steady-state simulation frequencies for small signal analysis")
    if _v is None:
        parts.append("Choose all steady-state simulation frequencies = on")
    elif _on(_v):
        parts.append("Choose all steady-state simulation frequencies = on")
    else:
        parts.append("Choose all steady-state simulation frequencies = off")
    # Small signal frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Small signal frequencies")
    if _v not in (None, ''):
        parts.append("Frequencies for small signal transient simulation = " + _one(_v))
    # Populate Frequencies：按钮型，只有帮助说明
    parts.append("Tool to choose small signal transient frequencies")
    # Relative tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative tolerance")
    if _v in (None, ''):
        parts.append("Relative newton tolerance for system variables = 1e-3")
    else:
        parts.append("Relative newton tolerance for system variables = " + _one(_v))
    # Absolute tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance")
    if _v in (None, ''):
        parts.append("Absolute newton tolerance for system variables = 1e-6")
    else:
        parts.append("Absolute newton tolerance for system variables = " + _one(_v))
    # Maximum iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iterations")
    if _v in (None, ''):
        parts.append("Number iterations required for convergence = 10")
    else:
        parts.append("Number iterations required for convergence = " + _one(_v))
    # Error estimation：选择量，按文档取值分支
    _v = _get(values, "Error estimation")
    if _v is None:
        parts.append("Check for error of convergence in system variables 2-norm over all = variables")
    elif _same(_v, "variables"):
        parts.append("Check for error of convergence in system variables 2-norm over all = variables")
    elif _same(_v, "Each variable separately"):
        parts.append("Check for error of convergence in system variables 2-norm over all = Each variable separately")
    else:
        parts.append("Check for error of convergence in system variables 2-norm over all = " + _one(_v))
    # Restore Default Settings：按钮型，只有帮助说明
    parts.append("Restore newton solver to default values")

