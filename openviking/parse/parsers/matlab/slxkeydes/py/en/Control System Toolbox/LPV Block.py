# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Control System Toolbox/Linear Parameter Varying/LPV_System.md
"""块描述：LPV Block（Control System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LPV Block"
TITLE = "LPV System"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Control System Toolbox/Linear Parameter Varying/LPV_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Simulate linear parameter-varying (LPV) systems"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "A linear parameter-varying (LPV) system is a linear state-space model whose dynamics vary as a function of certain time-varying parameters called scheduling parameters."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Input signal scalar | vector"),
    ("par", "input", "Parameter values scalar | vector"),
    ("IC", "input", "Initial condition vector"),
    ("y", "output", "Model output scalar | vector"),
    ("x", "output", "State values scalar | vector"),
    ("dx", "output", "State derivative values scalar | vector"),
    ("ss", "output", "Local state-space model bus"),
    ("offset", "output", "LPV model offsets bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("State-space array", "State-space array", "Array of state-space models ss or idss model array", "value", None),
    ("Initial condition source", "Initial condition source", "Option to set initial condition using external signal", "choice", "internal"),
    ("Initial condition", "Initial condition", "Initial conditions", "value", "0"),
    ("Operating Point Offsets", "Operating Point Offsets", "Offset specification format Specify", "value", "Offsets as double arrays"),
    ("Input offset", "Input offset", "Input offset", "value", "0"),
    ("Output offset", "Output offset", "Output offset", "value", "0"),
    ("State offset", "State offset", "State offset", "value", "0"),
    ("State derivative/update offset", "State derivative/update offset", "State derivative or update offset array", "value", None),
    ("Struct array", "Struct array", "Offsets structure array", "value", None),
    ("Coefficients To Fix", "Coefficients To Fix", "Fixed coefficients of state-space matrices false or", "value", "0"),
    ("Read values from", "Read values from", "Source for values of fixed coefficients", "value", None),
    ("Interpolation method", "Interpolation method", "Interpolation method", "choice", "Linear"),
    ("Extrapolation method", "Extrapolation method", "Extrapolation method", "choice", "Clip"),
    ("Index search method", "Index search method", "Prelookup algorithm", "choice", "Binary search"),
    ("Begin index search using previous index result", "Begin index search using previous index result", "Begin search at previous time step", "toggle", "on"),
    ("Block data type (discrete-time case only)", "Block data type (discrete-time case only)", "Block data type", "choice", "double"),
    ("Initial buffer size for delays", "Initial buffer size for delays", "Initial buffer size", "value", "1024"),
    ("Use fixed buffer size", "Use fixed buffer size", "Use fixed buffer size", "toggle", "off"),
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
    # State-space array：要填值或数据，取实例值或占位符
    _v = _get(values, "State-space array")
    if _v not in (None, ''):
        parts.append("Array of state-space models ss or idss model array = " + _one(_v))
    # Initial condition source：选择量，按文档取值分支
    _v = _get(values, "Initial condition source")
    if _v is None:
        parts.append("Option to set initial condition using external signal = internal")
    elif _same(_v, "internal"):
        parts.append("Option to set initial condition using external signal = internal")
    elif _same(_v, "external"):
        parts.append("Option to set initial condition using external signal = external")
    else:
        parts.append("Option to set initial condition using external signal = " + _one(_v))
    # Initial condition：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition")
    if _v in (None, ''):
        parts.append("Initial conditions = 0")
    else:
        parts.append("Initial conditions = " + _one(_v))
    # Operating Point Offsets：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating Point Offsets")
    if _v in (None, ''):
        parts.append("Offset specification format Specify = Offsets as double arrays")
    else:
        parts.append("Offset specification format Specify = " + _one(_v))
    # Input offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Input offset")
    if _v in (None, ''):
        parts.append("Input offset = 0")
    else:
        parts.append("Input offset = " + _one(_v))
    # Output offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Output offset")
    if _v in (None, ''):
        parts.append("Output offset = 0")
    else:
        parts.append("Output offset = " + _one(_v))
    # State offset：要填值或数据，取实例值或占位符
    _v = _get(values, "State offset")
    if _v in (None, ''):
        parts.append("State offset = 0")
    else:
        parts.append("State offset = " + _one(_v))
    # State derivative/update offset：要填值或数据，取实例值或占位符
    _v = _get(values, "State derivative/update offset")
    if _v not in (None, ''):
        parts.append("State derivative or update offset array = " + _one(_v))
    # Struct array：要填值或数据，取实例值或占位符
    _v = _get(values, "Struct array")
    if _v not in (None, ''):
        parts.append("Offsets structure array = " + _one(_v))
    # Coefficients To Fix：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients To Fix")
    if _v in (None, ''):
        parts.append("Fixed coefficients of state-space matrices false or = 0")
    else:
        parts.append("Fixed coefficients of state-space matrices false or = " + _one(_v))
    # Read values from：要填值或数据，取实例值或占位符
    _v = _get(values, "Read values from")
    if _v not in (None, ''):
        parts.append("Source for values of fixed coefficients = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Interpolation method = Linear")
    elif _same(_v, "Linear"):
        parts.append("Interpolation method = Linear")
    elif _same(_v, "Nearest"):
        parts.append("Interpolation method = Nearest")
    elif _same(_v, "Flat"):
        parts.append("Interpolation method = Flat")
    else:
        parts.append("Interpolation method = " + _one(_v))
    # Extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("Extrapolation method = Clip")
    elif _same(_v, "Clip"):
        parts.append("Extrapolation method = Clip")
    elif _same(_v, "Linear"):
        parts.append("Extrapolation method = Linear")
    else:
        parts.append("Extrapolation method = " + _one(_v))
    # Index search method：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("Prelookup algorithm = Binary search")
    elif _same(_v, "Binary search"):
        parts.append("Prelookup algorithm = Binary search")
    elif _same(_v, "Linear search"):
        parts.append("Prelookup algorithm = Linear search")
    else:
        parts.append("Prelookup algorithm = " + _one(_v))
    # Begin index search using previous index result：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("Begin search at previous time step = on")
    elif _on(_v):
        parts.append("Begin search at previous time step = on")
    else:
        parts.append("Begin search at previous time step = off")
    # Block data type (discrete-time case only)：选择量，按文档取值分支
    _v = _get(values, "Block data type (discrete-time case only)")
    if _v is None:
        parts.append("Block data type = double")
    elif _same(_v, "double"):
        parts.append("Block data type = double")
    elif _same(_v, "single"):
        parts.append("Block data type = single")
    else:
        parts.append("Block data type = " + _one(_v))
    # Initial buffer size for delays：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial buffer size for delays")
    if _v in (None, ''):
        parts.append("Initial buffer size = 1024")
    else:
        parts.append("Initial buffer size = " + _one(_v))
    # Use fixed buffer size：开关量，if/else 分支
    _v = _get(values, "Use fixed buffer size")
    if _v is None:
        parts.append("Use fixed buffer size = off")
    elif _on(_v):
        parts.append("Use fixed buffer size = on")
    else:
        parts.append("Use fixed buffer size = off")

