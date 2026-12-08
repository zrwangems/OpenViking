# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset HDL Support/Sensor Decoders/Speed_Measurement.md
"""块描述：Speed Measurement（Motor Control Blockset HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Speed Measurement"
TITLE = "Speed Measurement"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Sensor Decoders/Speed_Measurement.md",
    "Motor Control Blockset/Sensor Decoders/Speed_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute speed from rotor angular position"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Speed Measurement block calculates the angular speed from the angular position of the rotor by calculating the change in the angular position with respect to time."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("θ", "input", "Angular position of rotor scalar"),
    ("Ts", "input", "Sample time after which block executes again scalar"),
    ("⍵", "output", "Angular speed of rotor scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Position unit", "Position unit", "Unit of angular position", "choice", "Radians"),
    ("Position scaling datatype", "Position scaling datatype", "Range for mapping input position", "choice", "uint32"),
    ("Speed calculation criteria", "Speed calculation criteria", "Method of speed calculation", "choice", "Maximum application speed"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "100e-6"),
    ("Maximum application speed (RPM)", "Maximum application speed (RPM)", "Maximum measurable rotor speed", "value", "1000"),
    ("Speed Resolution (RPM)", "Speed Resolution (RPM)", "Minimum detectable speed", "value", "5e-6"),
    ("Delays for speed calculation (number of samples)", "Delays for speed calculation (number of samples)", "Number of angular position samples measured 299 or", "value", "28"),
    ("Maximum measurable speed (RPM)", "Maximum measurable speed (RPM)", "Maximum measurable speed 1000 or 10344.8276 or", "value", "10713.2857"),
    ("Measurable speed resolution (RPM)", "Measurable speed resolution (RPM)", "Minimum speed resolution used for speed computation 4.6566e-07 or", "value", "4.9892e-06"),
    ("Speed unit", "Speed unit", "Unit of angular speed output", "choice", "RPM"),
    ("Per unit speed (RPM)", "Per unit speed (RPM)", "Speed (in RPM) for per-unit calculation 1000", "value", None),
    ("Speed data type", "Speed data type", "Data type of angular speed output", "choice", "single"),
    ("Use input port for Discrete step size", "Use input port for Discrete step size", "Specify sample step size with input port", "toggle", "off"),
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
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of angular position = Radians")
    elif _same(_v, "Radians"):
        parts.append("Unit of angular position = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of angular position = Degrees")
    elif _same(_v, "Per unit"):
        parts.append("Unit of angular position = Per unit")
    else:
        parts.append("Unit of angular position = " + _one(_v))
    # Position scaling datatype：选择量，按文档取值分支
    _v = _get(values, "Position scaling datatype")
    if _v is None:
        parts.append("Range for mapping input position = uint32")
    elif _same(_v, "uint32"):
        parts.append("Range for mapping input position = uint32")
    elif _same(_v, "uint16"):
        parts.append("Range for mapping input position = uint16")
    elif _same(_v, "uint64"):
        parts.append("Range for mapping input position = uint64")
    else:
        parts.append("Range for mapping input position = " + _one(_v))
    # Speed calculation criteria：选择量，按文档取值分支
    _v = _get(values, "Speed calculation criteria")
    if _v is None:
        parts.append("Method of speed calculation = Maximum application speed")
    elif _same(_v, "Maximum application speed"):
        parts.append("Method of speed calculation = Maximum application speed")
    elif _same(_v, "Speed resolution"):
        parts.append("Method of speed calculation = Speed resolution")
    elif _same(_v, "Time interval for speed calculation"):
        parts.append("Method of speed calculation = Time interval for speed calculation")
    else:
        parts.append("Method of speed calculation = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 100e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Maximum application speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application speed (RPM)")
    if _v in (None, ''):
        parts.append("Maximum measurable rotor speed = 1000")
    else:
        parts.append("Maximum measurable rotor speed = " + _one(_v))
    # Speed Resolution (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed Resolution (RPM)")
    if _v in (None, ''):
        parts.append("Minimum detectable speed = 5e-6")
    else:
        parts.append("Minimum detectable speed = " + _one(_v))
    # Delays for speed calculation (number of samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Delays for speed calculation (number of samples)")
    if _v in (None, ''):
        parts.append("Number of angular position samples measured 299 or = 28")
    else:
        parts.append("Number of angular position samples measured 299 or = " + _one(_v))
    # Maximum measurable speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum measurable speed (RPM)")
    if _v in (None, ''):
        parts.append("Maximum measurable speed 1000 or 10344.8276 or = 10713.2857")
    else:
        parts.append("Maximum measurable speed 1000 or 10344.8276 or = " + _one(_v))
    # Measurable speed resolution (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurable speed resolution (RPM)")
    if _v in (None, ''):
        parts.append("Minimum speed resolution used for speed computation 4.6566e-07 or = 4.9892e-06")
    else:
        parts.append("Minimum speed resolution used for speed computation 4.6566e-07 or = " + _one(_v))
    # Speed unit：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("Unit of angular speed output = RPM")
    elif _same(_v, "RPM"):
        parts.append("Unit of angular speed output = RPM")
    elif _same(_v, "Degrees/Sec"):
        parts.append("Unit of angular speed output = Degrees/Sec")
    elif _same(_v, "Radians/Sec"):
        parts.append("Unit of angular speed output = Radians/Sec")
    elif _same(_v, "Per unit based on maximum measurable speed"):
        parts.append("Unit of angular speed output = Per unit based on maximum measurable speed")
    elif _same(_v, "Per unit based on dialog"):
        parts.append("Unit of angular speed output = Per unit based on dialog")
    else:
        parts.append("Unit of angular speed output = " + _one(_v))
    # Per unit speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit speed (RPM)")
    if _v not in (None, ''):
        parts.append("Speed (in RPM) for per-unit calculation 1000 = " + _one(_v))
    # Speed data type：选择量，按文档取值分支
    _v = _get(values, "Speed data type")
    if _v is None:
        parts.append("Data type of angular speed output = single")
    elif _same(_v, "single"):
        parts.append("Data type of angular speed output = single")
    elif _same(_v, "double"):
        parts.append("Data type of angular speed output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of angular speed output = fixed point")
    else:
        parts.append("Data type of angular speed output = " + _one(_v))
    # Use input port for Discrete step size：开关量，if/else 分支
    _v = _get(values, "Use input port for Discrete step size")
    if _v is None:
        parts.append("Specify sample step size with input port = off")
    elif _on(_v):
        parts.append("Specify sample step size with input port = on")
    else:
        parts.append("Specify sample step size with input port = off")

