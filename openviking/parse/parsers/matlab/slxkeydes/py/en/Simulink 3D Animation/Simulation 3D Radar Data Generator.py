# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Radar_Data_Generator.md
"""块描述：Simulation 3D Radar Data Generator（Simulink 3D Animation，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Radar Data Generator"
TITLE = "Simulation 3D Radar Data Generator"
TOOLBOX = "Simulink 3D Animation"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Radar_Data_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate radar sensor detections and tracks"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Radar Data Generator block requires Radar Toolbox. The Simulation 3D Radar Data Generator block generates detection and track reports of targets from a radar sensor model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Clustered detections", "output", "Clustered object detections Simulink ® bus containing MATLAB ® structure"),
    ("Tracks", "output", "Object tracks Simulink bus containing MATLAB structure"),
    ("Detections", "output", "Unclustered object detections Simulink bus containing MATLAB structure"),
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
    ("Coordinate system", "Coordinate system", "Coordinate system for actor transformation", "choice", "Default"),
    ("Mounting location", "Mounting location", "Sensor mounting location Origin", "value", None),
    ("Specify offset", "Specify offset", "Specify offset from mounting location", "toggle", "off"),
    ("Relative translation [X, Y, Z]", "Relative translation [X, Y, Z]", "Translation offset relative to mounting location", "value", "[0, 0, 0]"),
    ("Relative rotation [Roll, Pitch, Yaw]", "Relative rotation [Roll, Pitch, Yaw]", "Rotational offset relative to mounting location", "value", "[0, 0, 0]"),
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "Enable radar to measure target elevation angles", "toggle", "on"),
    ("Enable range rate measurements", "Enable range rate measurements", "Enable radar to measure target range rates", "toggle", "on"),
    ("Add measurement noise to observations", "Add measurement noise to observations", "Enable addition of noise to radar sensor measurements", "toggle", "on"),
    ("Enable generation of reports from false observations", "Enable generation of reports from false observations", "Enable creating false alarm radar detections", "toggle", "on"),
    ("Maximum number of target reports", "Maximum number of target reports", "Maximum number of detections or tracks", "value", "50"),
    ("Format of generated target reports", "Format of generated target reports", "Format of generated target reports", "choice", "Clustered detections"),
    ("Coordinate frame used to report detections", "Coordinate frame used to report detections", "Coordinate system of reported detections", "choice", "Body"),
    ("Azimuthal resolution (deg)", "Azimuthal resolution (deg)", "Azimuth resolution of radar", "value", "4"),
    ("Elevation resolution (deg)", "Elevation resolution (deg)", "Elevation resolution of radar", "value", "5"),
    ("Range resolution (m)", "Range resolution (m)", "Range resolution of radar", "value", "2.5"),
    ("Range rate resolution (m/s)", "Range rate resolution (m/s)", "Range rate resolution of radar", "value", "0.5"),
    ("Azimuth bias fraction", "Azimuth bias fraction", "Azimuth bias fraction of radar", "value", "0.1"),
    ("Elevation bias fraction", "Elevation bias fraction", "Elevation bias fraction of radar", "value", "0.1"),
    ("Range bias fraction", "Range bias fraction", "Range bias fraction", "value", "0.05"),
    ("Range rate bias fraction", "Range rate bias fraction", "Range rate bias fraction", "value", "0.05"),
    ("Total angular field of view [AZ, EL] (deg)", "Total angular field of view [AZ, EL] (deg)", "Angular field of view of radar", "value", "[20 5]"),
    ("Range limits [MIN, MAX] (m)", "Range limits [MIN, MAX] (m)", "Minimum and maximum range of radar", "value", "[0 150]"),
    ("Range rate limits [MIN, MAX] (m/s)", "Range rate limits [MIN, MAX] (m/s)", "Minimum and maximum range rate of radar", "value", "(m/s) [-100 100]"),
    ("Detection probability", "Detection probability", "Probability of detecting a target", "value", "0.9"),
    ("False alarm rate", "False alarm rate", "False alarm report rate", "value", "1e-06"),
    ("Reference target range (m)", "Reference target range (m)", "Reference range for given probability of detection", "value", "100"),
    ("Reference target RCS (dBsm)", "Reference target RCS (dBsm)", "Reference radar cross-section for given probability of detection", "value", "0"),
    ("Center frequency (Hz)", "Center frequency (Hz)", "Center frequency of radar band", "value", "77e9"),
    ("Select method to specify initial seed", "Select method to specify initial seed", "Method to specify random number generator seed", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "Random number generator seed", "value", "0"),
    ("Actor types to oversample", "Actor types to oversample", "Actor type for improved target detection Simulation 3D", "choice", "Vehicles"),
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
    # Coordinate system：选择量，按文档取值分支
    _v = _get(values, "Coordinate system")
    if _v is None:
        parts.append("Coordinate system for actor transformation = Default")
    elif _same(_v, "Default"):
        parts.append("Coordinate system for actor transformation = Default")
    elif _same(_v, "MATLAB"):
        parts.append("Coordinate system for actor transformation = MATLAB")
    elif _same(_v, "ISO8855"):
        parts.append("Coordinate system for actor transformation = ISO8855")
    elif _same(_v, "AERO"):
        parts.append("Coordinate system for actor transformation = AERO")
    elif _same(_v, "VRML"):
        parts.append("Coordinate system for actor transformation = VRML")
    elif _same(_v, "SAE"):
        parts.append("Coordinate system for actor transformation = SAE")
    else:
        parts.append("Coordinate system for actor transformation = " + _one(_v))
    # Mounting location：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location")
    if _v not in (None, ''):
        parts.append("Sensor mounting location Origin = " + _one(_v))
    # Specify offset：开关量，if/else 分支
    _v = _get(values, "Specify offset")
    if _v is None:
        parts.append("Specify offset from mounting location = off")
    elif _on(_v):
        parts.append("Specify offset from mounting location = on")
    else:
        parts.append("Specify offset from mounting location = off")
    # Relative translation [X, Y, Z]：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative translation [X, Y, Z]")
    if _v in (None, ''):
        parts.append("Translation offset relative to mounting location = [0, 0, 0]")
    else:
        parts.append("Translation offset relative to mounting location = " + _one(_v))
    # Relative rotation [Roll, Pitch, Yaw]：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative rotation [Roll, Pitch, Yaw]")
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
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("Enable radar to measure target elevation angles = on")
    elif _on(_v):
        parts.append("Enable radar to measure target elevation angles = on")
    else:
        parts.append("Enable radar to measure target elevation angles = off")
    # Enable range rate measurements：开关量，if/else 分支
    _v = _get(values, "Enable range rate measurements")
    if _v is None:
        parts.append("Enable radar to measure target range rates = on")
    elif _on(_v):
        parts.append("Enable radar to measure target range rates = on")
    else:
        parts.append("Enable radar to measure target range rates = off")
    # Add measurement noise to observations：开关量，if/else 分支
    _v = _get(values, "Add measurement noise to observations")
    if _v is None:
        parts.append("Enable addition of noise to radar sensor measurements = on")
    elif _on(_v):
        parts.append("Enable addition of noise to radar sensor measurements = on")
    else:
        parts.append("Enable addition of noise to radar sensor measurements = off")
    # Enable generation of reports from false observations：开关量，if/else 分支
    _v = _get(values, "Enable generation of reports from false observations")
    if _v is None:
        parts.append("Enable creating false alarm radar detections = on")
    elif _on(_v):
        parts.append("Enable creating false alarm radar detections = on")
    else:
        parts.append("Enable creating false alarm radar detections = off")
    # Maximum number of target reports：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of target reports")
    if _v in (None, ''):
        parts.append("Maximum number of detections or tracks = 50")
    else:
        parts.append("Maximum number of detections or tracks = " + _one(_v))
    # Format of generated target reports：选择量，按文档取值分支
    _v = _get(values, "Format of generated target reports")
    if _v is None:
        parts.append("Format of generated target reports = Clustered detections")
    elif _same(_v, "Clustered detections"):
        parts.append("Format of generated target reports = Clustered detections")
    elif _same(_v, "Tracks"):
        parts.append("Format of generated target reports = Tracks")
    elif _same(_v, "Detections"):
        parts.append("Format of generated target reports = Detections")
    else:
        parts.append("Format of generated target reports = " + _one(_v))
    # Coordinate frame used to report detections：选择量，按文档取值分支
    _v = _get(values, "Coordinate frame used to report detections")
    if _v is None:
        parts.append("Coordinate system of reported detections = Body")
    elif _same(_v, "Body"):
        parts.append("Coordinate system of reported detections = Body")
    elif _same(_v, "Sensor rectangular"):
        parts.append("Coordinate system of reported detections = Sensor rectangular")
    elif _same(_v, "Sensor spherical"):
        parts.append("Coordinate system of reported detections = Sensor spherical")
    else:
        parts.append("Coordinate system of reported detections = " + _one(_v))
    # Azimuthal resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal resolution (deg)")
    if _v in (None, ''):
        parts.append("Azimuth resolution of radar = 4")
    else:
        parts.append("Azimuth resolution of radar = " + _one(_v))
    # Elevation resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution (deg)")
    if _v in (None, ''):
        parts.append("Elevation resolution of radar = 5")
    else:
        parts.append("Elevation resolution of radar = " + _one(_v))
    # Range resolution (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range resolution (m)")
    if _v in (None, ''):
        parts.append("Range resolution of radar = 2.5")
    else:
        parts.append("Range resolution of radar = " + _one(_v))
    # Range rate resolution (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate resolution (m/s)")
    if _v in (None, ''):
        parts.append("Range rate resolution of radar = 0.5")
    else:
        parts.append("Range rate resolution of radar = " + _one(_v))
    # Azimuth bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth bias fraction")
    if _v in (None, ''):
        parts.append("Azimuth bias fraction of radar = 0.1")
    else:
        parts.append("Azimuth bias fraction of radar = " + _one(_v))
    # Elevation bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation bias fraction")
    if _v in (None, ''):
        parts.append("Elevation bias fraction of radar = 0.1")
    else:
        parts.append("Elevation bias fraction of radar = " + _one(_v))
    # Range bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Range bias fraction")
    if _v in (None, ''):
        parts.append("Range bias fraction = 0.05")
    else:
        parts.append("Range bias fraction = " + _one(_v))
    # Range rate bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate bias fraction")
    if _v in (None, ''):
        parts.append("Range rate bias fraction = 0.05")
    else:
        parts.append("Range rate bias fraction = " + _one(_v))
    # Total angular field of view [AZ, EL] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Total angular field of view [AZ, EL] (deg)")
    if _v in (None, ''):
        parts.append("Angular field of view of radar = [20 5]")
    else:
        parts.append("Angular field of view of radar = " + _one(_v))
    # Range limits [MIN, MAX] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range limits [MIN, MAX] (m)")
    if _v in (None, ''):
        parts.append("Minimum and maximum range of radar = [0 150]")
    else:
        parts.append("Minimum and maximum range of radar = " + _one(_v))
    # Range rate limits [MIN, MAX] (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate limits [MIN, MAX] (m/s)")
    if _v in (None, ''):
        parts.append("Minimum and maximum range rate of radar = (m/s) [-100 100]")
    else:
        parts.append("Minimum and maximum range rate of radar = " + _one(_v))
    # Detection probability：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability")
    if _v in (None, ''):
        parts.append("Probability of detecting a target = 0.9")
    else:
        parts.append("Probability of detecting a target = " + _one(_v))
    # False alarm rate：要填值或数据，取实例值或占位符
    _v = _get(values, "False alarm rate")
    if _v in (None, ''):
        parts.append("False alarm report rate = 1e-06")
    else:
        parts.append("False alarm report rate = " + _one(_v))
    # Reference target range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference target range (m)")
    if _v in (None, ''):
        parts.append("Reference range for given probability of detection = 100")
    else:
        parts.append("Reference range for given probability of detection = " + _one(_v))
    # Reference target RCS (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference target RCS (dBsm)")
    if _v in (None, ''):
        parts.append("Reference radar cross-section for given probability of detection = 0")
    else:
        parts.append("Reference radar cross-section for given probability of detection = " + _one(_v))
    # Center frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency (Hz)")
    if _v in (None, ''):
        parts.append("Center frequency of radar band = 77e9")
    else:
        parts.append("Center frequency of radar band = " + _one(_v))
    # Select method to specify initial seed：选择量，按文档取值分支
    _v = _get(values, "Select method to specify initial seed")
    if _v is None:
        parts.append("Method to specify random number generator seed = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("Method to specify random number generator seed = Repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("Method to specify random number generator seed = Specify seed")
    elif _same(_v, "Not repeatable"):
        parts.append("Method to specify random number generator seed = Not repeatable")
    else:
        parts.append("Method to specify random number generator seed = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("Random number generator seed = 0")
    else:
        parts.append("Random number generator seed = " + _one(_v))
    # Actor types to oversample：选择量，按文档取值分支
    _v = _get(values, "Actor types to oversample")
    if _v is None:
        parts.append("Actor type for improved target detection Simulation 3D = Vehicles")
    elif _same(_v, "Vehicles"):
        parts.append("Actor type for improved target detection Simulation 3D = Vehicles")
    elif _same(_v, "None"):
        parts.append("Actor type for improved target detection Simulation 3D = None")
    elif _same(_v, "Simulation 3D Actors"):
        parts.append("Actor type for improved target detection Simulation 3D = Simulation 3D Actors")
    elif _same(_v, "All Actors"):
        parts.append("Actor type for improved target detection Simulation 3D = All Actors")
    else:
        parts.append("Actor type for improved target detection Simulation 3D = " + _one(_v))

