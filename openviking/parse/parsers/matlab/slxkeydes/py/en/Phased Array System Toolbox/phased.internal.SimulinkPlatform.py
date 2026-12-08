# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Environment and Target/Motion_Platform.md
"""块描述：phased.internal.SimulinkPlatform（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkPlatform"
TITLE = "Motion Platform"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Environment and Target/Motion_Platform.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Motion platform"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Motion Platform block models the motion of multiple platforms such as airplanes, ground vehicles, and/or receiving and transmitting sensors arrays, determining their positions and velocities."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ref", "input", "Reference time input scalar"),
    ("Vel", "input", "Platform velocity input real-valued 3-by- N matrix"),
    ("Acl", "input", "Platform acceleration input real-valued 3-by- N matrix"),
    ("Pos", "output", "Platform position output real-valued 3-by- N matrix"),
    ("Vel", "output", "Platform velocity output real-valued 3-by- N matrix"),
    ("LAxes", "output", "Platform orientation output real-valued 3-by-3-by- N matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model of object motion", "Model of object motion", "Object motion model", "choice", "Velocity"),
    ("Initial position (m)", "Initial position (m)", "Initial position of platform [0;0;0]", "value", None),
    ("Initial velocity (m/s)", "Initial velocity (m/s)", "Initial velocity of platform [0;0;0]", "value", None),
    ("Source of velocity", "Source of velocity", "Source of velocity data", "choice", "Property"),
    ("Velocity (m/s)", "Velocity (m/s)", "Current velocity of platform [0;0;0]", "value", None),
    ("Source of acceleration", "Source of acceleration", "Source of acceleration data", "choice", "Property"),
    ("Acceleration (m/s^2)", "Acceleration (m/s^2)", "Acceleration of platform [0;0;0]", "value", None),
    ("Custom trajectory waypoints", "Custom trajectory waypoints", "Custom trajectory waypoints [ 0, 0, 0, 0, 0, 0, 0; 1, 0, 0, 0, 0, 0, 0 ]", "value", None),
    ("Mechanical scanning mode", "Mechanical scanning mode", "Mechanical scanning mode", "choice", "None"),
    ("Initial scan angle (deg)", "Initial scan angle (deg)", "Initial scan angle of platform 0", "value", None),
    ("Azimuth scan angle span (deg)", "Azimuth scan angle span (deg)", "Azimuth span [-60,60]", "value", None),
    ("Azimuth scan rate (deg/s)", "Azimuth scan rate (deg/s)", "Azimuth scan rate 10", "value", None),
    ("Initial orientation axes", "Initial orientation axes", "Initial orientation axes of platform eye(3)", "value", None),
    ("Enable orientation axes output", "Enable orientation axes output", "Output orientation axes", "toggle", "off"),
    ("Source of elapsed simulation time", "Source of elapsed simulation time", "Source of elapsed simulation time", "choice", "Auto"),
    ("Inherit sample rate", "Inherit sample rate", "Inherit sample rate from upstream blocks", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sampling rate of signal", "value", "1e6"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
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
    # Model of object motion：选择量，按文档取值分支
    _v = _get(values, "Model of object motion")
    if _v is None:
        parts.append("Object motion model = Velocity")
    elif _same(_v, "Velocity"):
        parts.append("Object motion model = Velocity")
    elif _same(_v, "Acceleration"):
        parts.append("Object motion model = Acceleration")
    elif _same(_v, "Custom"):
        parts.append("Object motion model = Custom")
    else:
        parts.append("Object motion model = " + _one(_v))
    # Initial position (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position (m)")
    if _v not in (None, ''):
        parts.append("Initial position of platform [0;0;0] = " + _one(_v))
    # Initial velocity (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity (m/s)")
    if _v not in (None, ''):
        parts.append("Initial velocity of platform [0;0;0] = " + _one(_v))
    # Source of velocity：选择量，按文档取值分支
    _v = _get(values, "Source of velocity")
    if _v is None:
        parts.append("Source of velocity data = Property")
    elif _same(_v, "Property"):
        parts.append("Source of velocity data = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of velocity data = Input port")
    else:
        parts.append("Source of velocity data = " + _one(_v))
    # Velocity (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity (m/s)")
    if _v not in (None, ''):
        parts.append("Current velocity of platform [0;0;0] = " + _one(_v))
    # Source of acceleration：选择量，按文档取值分支
    _v = _get(values, "Source of acceleration")
    if _v is None:
        parts.append("Source of acceleration data = Property")
    elif _same(_v, "Property"):
        parts.append("Source of acceleration data = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of acceleration data = Input port")
    else:
        parts.append("Source of acceleration data = " + _one(_v))
    # Acceleration (m/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration (m/s^2)")
    if _v not in (None, ''):
        parts.append("Acceleration of platform [0;0;0] = " + _one(_v))
    # Custom trajectory waypoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom trajectory waypoints")
    if _v not in (None, ''):
        parts.append("Custom trajectory waypoints [ 0, 0, 0, 0, 0, 0, 0; 1, 0, 0, 0, 0, 0, 0 ] = " + _one(_v))
    # Mechanical scanning mode：选择量，按文档取值分支
    _v = _get(values, "Mechanical scanning mode")
    if _v is None:
        parts.append("Mechanical scanning mode = None")
    elif _same(_v, "None"):
        parts.append("Mechanical scanning mode = None")
    elif _same(_v, "Circular"):
        parts.append("Mechanical scanning mode = Circular")
    elif _same(_v, "Sector"):
        parts.append("Mechanical scanning mode = Sector")
    else:
        parts.append("Mechanical scanning mode = " + _one(_v))
    # Initial scan angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial scan angle (deg)")
    if _v not in (None, ''):
        parts.append("Initial scan angle of platform 0 = " + _one(_v))
    # Azimuth scan angle span (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth scan angle span (deg)")
    if _v not in (None, ''):
        parts.append("Azimuth span [-60,60] = " + _one(_v))
    # Azimuth scan rate (deg/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth scan rate (deg/s)")
    if _v not in (None, ''):
        parts.append("Azimuth scan rate 10 = " + _one(_v))
    # Initial orientation axes：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial orientation axes")
    if _v not in (None, ''):
        parts.append("Initial orientation axes of platform eye(3) = " + _one(_v))
    # Enable orientation axes output：开关量，if/else 分支
    _v = _get(values, "Enable orientation axes output")
    if _v is None:
        parts.append("Output orientation axes = off")
    elif _on(_v):
        parts.append("Output orientation axes = on")
    else:
        parts.append("Output orientation axes = off")
    # Source of elapsed simulation time：选择量，按文档取值分支
    _v = _get(values, "Source of elapsed simulation time")
    if _v is None:
        parts.append("Source of elapsed simulation time = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of elapsed simulation time = Auto")
    elif _same(_v, "Derive from reference input port"):
        parts.append("Source of elapsed simulation time = Derive from reference input port")
    else:
        parts.append("Source of elapsed simulation time = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("Inherit sample rate from upstream blocks = on")
    elif _on(_v):
        parts.append("Inherit sample rate from upstream blocks = on")
    else:
        parts.append("Inherit sample rate from upstream blocks = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sampling rate of signal = 1e6")
    else:
        parts.append("Sampling rate of signal = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Block simulation method Interpreted = Code Generation")
    else:
        parts.append("Block simulation method Interpreted = " + _one(_v))

