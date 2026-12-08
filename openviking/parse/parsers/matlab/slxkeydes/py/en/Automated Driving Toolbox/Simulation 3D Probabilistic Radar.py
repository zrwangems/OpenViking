# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Simulation 3D/Simulation_3D_Probabilistic_Radar.md
"""块描述：Simulation 3D Probabilistic Radar（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Probabilistic Radar"
TITLE = "Simulation 3D Probabilistic Radar"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Simulation 3D/Simulation_3D_Probabilistic_Radar.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Probabilistic radar sensor model in 3D simulation environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Probabilistic Radar block requires Simulink® 3D Animation™."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "output", "Object detections Simulink bus containing MATLAB ® structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sensor identifier", "Sensor identifier", "Unique sensor identifier", "value", "1"),
    ("Parent name", "Parent name", "Name of parent vehicle Scene", "choice", "Origin"),
    ("Mounting location", "Mounting location", "Sensor mounting location", "value", "Origin"),
    ("Specify offset", "Specify offset", "Specify offset from mounting location", "toggle", "off"),
    ("Relative translation [X, Y, Z] (m)", "Relative translation [X, Y, Z] (m)", "Translation offset relative to mounting location", "value", "[0, 0, 0]"),
    ("Relative rotation [Roll, Pitch, Yaw] (deg)", "Relative rotation [Roll, Pitch, Yaw] (deg)", "Rotational offset relative to mounting location", "value", "[0, 0, 0]"),
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Azimuthal resolution of radar (deg)", "Azimuthal resolution of radar (deg)", "Azimuth resolution of radar", "value", "4"),
    ("Elevation resolution of radar (deg)", "Elevation resolution of radar (deg)", "Elevation resolution of radar", "value", "5"),
    ("Range resolution of radar (m)", "Range resolution of radar (m)", "Range resolution of radar", "value", "2.5"),
    ("Range rate resolution of radar (m/s)", "Range rate resolution of radar (m/s)", "Range rate resolution of the radar", "value", "0.5"),
    ("Fractional azimuthal bias component", "Fractional azimuthal bias component", "Azimuth bias fraction", "value", "0.1"),
    ("Fractional elevation bias component", "Fractional elevation bias component", "Elevation bias fraction", "value", "0.1"),
    ("Fractional range bias component", "Fractional range bias component", "Range bias fraction", "value", "0.05"),
    ("Fractional range rate bias component", "Fractional range rate bias component", "Range rate bias fraction", "value", "0.05"),
    ("Field of view (deg)", "Field of view (deg)", "Field of view", "value", "[20, 5]"),
    ("Detection ranges (m)", "Detection ranges (m)", "Detection range", "value", "[1, 150]"),
    ("Range rates (m/s)", "Range rates (m/s)", "Minimum and maximum detection range rates", "value", "[-100, 100]"),
    ("Detection probability", "Detection probability", "Probability that radar detects a target", "value", "0.9"),
    ("False alarm rate", "False alarm rate", "False alarm rate", "value", "1e-6"),
    ("Detection probability range (m):", "Detection probability range (m):", "Reference range for given probability of detection", "value", "100"),
    ("Reference radar cross section (dBsm)", "Reference radar cross section (dBsm)", "Reference radar cross section for given probability of detection", "value", "0"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "Enable radar to measure elevation", "toggle", "on"),
    ("Enable range rate measurements", "Enable range rate measurements", "Enable radar to measure range rate", "toggle", "on"),
    ("Enable measurement noise", "Enable measurement noise", "Enable adding noise to radar sensor measurements", "toggle", "on"),
    ("Enable false detections", "Enable false detections", "Enable reporting false alarm radar detections", "toggle", "on"),
    ("Random number generator method", "Random number generator method", "Method to set random number generator seed", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "Random number generator seed", "value", "0"),
    ("Maximum reported", "Maximum reported", "Maximum number of reported detections", "value", "50"),
    ("Coordinate system", "Coordinate system", "Coordinate system of reported detections Ego", "choice", "Cartesian"),
    ("Specify output bus name", "Specify output bus name", "Specify name of output bus", "toggle", "off"),
    ("Output bus name", "Output bus name", "Name of output bus", "choice", "BusSimulation3DRadarTruthSensor"),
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
    # Sensor identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor identifier")
    if _v in (None, ''):
        parts.append("Unique sensor identifier = 1")
    else:
        parts.append("Unique sensor identifier = " + _one(_v))
    # Parent name：选择量，按文档取值分支
    _v = _get(values, "Parent name")
    if _v is None:
        parts.append("Name of parent vehicle Scene = Origin")
    elif _same(_v, "Origin"):
        parts.append("Name of parent vehicle Scene = Origin")
    elif _same(_v, "vehicle name"):
        parts.append("Name of parent vehicle Scene = vehicle name")
    else:
        parts.append("Name of parent vehicle Scene = " + _one(_v))
    # Mounting location：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location")
    if _v in (None, ''):
        parts.append("Sensor mounting location = Origin")
    else:
        parts.append("Sensor mounting location = " + _one(_v))
    # Specify offset：开关量，if/else 分支
    _v = _get(values, "Specify offset")
    if _v is None:
        parts.append("Specify offset from mounting location = off")
    elif _on(_v):
        parts.append("Specify offset from mounting location = on")
    else:
        parts.append("Specify offset from mounting location = off")
    # Relative translation [X, Y, Z] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative translation [X, Y, Z] (m)")
    if _v in (None, ''):
        parts.append("Translation offset relative to mounting location = [0, 0, 0]")
    else:
        parts.append("Translation offset relative to mounting location = " + _one(_v))
    # Relative rotation [Roll, Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative rotation [Roll, Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("Rotational offset relative to mounting location = [0, 0, 0]")
    else:
        parts.append("Rotational offset relative to mounting location = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Azimuthal resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("Azimuth resolution of radar = 4")
    else:
        parts.append("Azimuth resolution of radar = " + _one(_v))
    # Elevation resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("Elevation resolution of radar = 5")
    else:
        parts.append("Elevation resolution of radar = " + _one(_v))
    # Range resolution of radar (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range resolution of radar (m)")
    if _v in (None, ''):
        parts.append("Range resolution of radar = 2.5")
    else:
        parts.append("Range resolution of radar = " + _one(_v))
    # Range rate resolution of radar (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate resolution of radar (m/s)")
    if _v in (None, ''):
        parts.append("Range rate resolution of the radar = 0.5")
    else:
        parts.append("Range rate resolution of the radar = " + _one(_v))
    # Fractional azimuthal bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional azimuthal bias component")
    if _v in (None, ''):
        parts.append("Azimuth bias fraction = 0.1")
    else:
        parts.append("Azimuth bias fraction = " + _one(_v))
    # Fractional elevation bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional elevation bias component")
    if _v in (None, ''):
        parts.append("Elevation bias fraction = 0.1")
    else:
        parts.append("Elevation bias fraction = " + _one(_v))
    # Fractional range bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range bias component")
    if _v in (None, ''):
        parts.append("Range bias fraction = 0.05")
    else:
        parts.append("Range bias fraction = " + _one(_v))
    # Fractional range rate bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range rate bias component")
    if _v in (None, ''):
        parts.append("Range rate bias fraction = 0.05")
    else:
        parts.append("Range rate bias fraction = " + _one(_v))
    # Field of view (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field of view (deg)")
    if _v in (None, ''):
        parts.append("Field of view = [20, 5]")
    else:
        parts.append("Field of view = " + _one(_v))
    # Detection ranges (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection ranges (m)")
    if _v in (None, ''):
        parts.append("Detection range = [1, 150]")
    else:
        parts.append("Detection range = " + _one(_v))
    # Range rates (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rates (m/s)")
    if _v in (None, ''):
        parts.append("Minimum and maximum detection range rates = [-100, 100]")
    else:
        parts.append("Minimum and maximum detection range rates = " + _one(_v))
    # Detection probability：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability")
    if _v in (None, ''):
        parts.append("Probability that radar detects a target = 0.9")
    else:
        parts.append("Probability that radar detects a target = " + _one(_v))
    # False alarm rate：要填值或数据，取实例值或占位符
    _v = _get(values, "False alarm rate")
    if _v in (None, ''):
        parts.append("False alarm rate = 1e-6")
    else:
        parts.append("False alarm rate = " + _one(_v))
    # Detection probability range (m):：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability range (m):")
    if _v in (None, ''):
        parts.append("Reference range for given probability of detection = 100")
    else:
        parts.append("Reference range for given probability of detection = " + _one(_v))
    # Reference radar cross section (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference radar cross section (dBsm)")
    if _v in (None, ''):
        parts.append("Reference radar cross section for given probability of detection = 0")
    else:
        parts.append("Reference radar cross section for given probability of detection = " + _one(_v))
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("Enable radar to measure elevation = on")
    elif _on(_v):
        parts.append("Enable radar to measure elevation = on")
    else:
        parts.append("Enable radar to measure elevation = off")
    # Enable range rate measurements：开关量，if/else 分支
    _v = _get(values, "Enable range rate measurements")
    if _v is None:
        parts.append("Enable radar to measure range rate = on")
    elif _on(_v):
        parts.append("Enable radar to measure range rate = on")
    else:
        parts.append("Enable radar to measure range rate = off")
    # Enable measurement noise：开关量，if/else 分支
    _v = _get(values, "Enable measurement noise")
    if _v is None:
        parts.append("Enable adding noise to radar sensor measurements = on")
    elif _on(_v):
        parts.append("Enable adding noise to radar sensor measurements = on")
    else:
        parts.append("Enable adding noise to radar sensor measurements = off")
    # Enable false detections：开关量，if/else 分支
    _v = _get(values, "Enable false detections")
    if _v is None:
        parts.append("Enable reporting false alarm radar detections = on")
    elif _on(_v):
        parts.append("Enable reporting false alarm radar detections = on")
    else:
        parts.append("Enable reporting false alarm radar detections = off")
    # Random number generator method：选择量，按文档取值分支
    _v = _get(values, "Random number generator method")
    if _v is None:
        parts.append("Method to set random number generator seed = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("Method to set random number generator seed = Repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("Method to set random number generator seed = Specify seed")
    elif _same(_v, "Not repeatable"):
        parts.append("Method to set random number generator seed = Not repeatable")
    else:
        parts.append("Method to set random number generator seed = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("Random number generator seed = 0")
    else:
        parts.append("Random number generator seed = " + _one(_v))
    # Maximum reported：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum reported")
    if _v in (None, ''):
        parts.append("Maximum number of reported detections = 50")
    else:
        parts.append("Maximum number of reported detections = " + _one(_v))
    # Coordinate system：选择量，按文档取值分支
    _v = _get(values, "Coordinate system")
    if _v is None:
        parts.append("Coordinate system of reported detections Ego = Cartesian")
    elif _same(_v, "Cartesian"):
        parts.append("Coordinate system of reported detections Ego = Cartesian")
    elif _same(_v, "Sensor Cartesian"):
        parts.append("Coordinate system of reported detections Ego = Sensor Cartesian")
    elif _same(_v, "Sensor spherical"):
        parts.append("Coordinate system of reported detections Ego = Sensor spherical")
    else:
        parts.append("Coordinate system of reported detections Ego = " + _one(_v))
    # Specify output bus name：开关量，if/else 分支
    _v = _get(values, "Specify output bus name")
    if _v is None:
        parts.append("Specify name of output bus = off")
    elif _on(_v):
        parts.append("Specify name of output bus = on")
    else:
        parts.append("Specify name of output bus = off")
    # Output bus name：选择量，按文档取值分支
    _v = _get(values, "Output bus name")
    if _v is None:
        parts.append("Name of output bus = BusSimulation3DRadarTruthSensor")
    elif _same(_v, "BusSimulation3DRadarTruthSensor"):
        parts.append("Name of output bus = BusSimulation3DRadarTruthSensor")
    elif _same(_v, "valid bus name"):
        parts.append("Name of output bus = valid bus name")
    else:
        parts.append("Name of output bus = " + _one(_v))

