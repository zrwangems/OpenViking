# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Radar Toolbox/Radar_Data_Generator.md
"""块描述：radar.internal.simulink.radarDataGenerator（Radar Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "radar.internal.simulink.radarDataGenerator"
TITLE = "Radar Data Generator"
TOOLBOX = "Radar Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Radar Toolbox/Radar_Data_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate radar sensor detections and tracks"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Radar Data Generator block reads target poses and time from a scenario reader and generates detection and track reports of targets from a radar sensor model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Targets (Body Frame)", "input", "Target poses Simulink ® bus containing MATLAB ® structure"),
    ("INS", "input", "Radar pose from INS Simulink bus containing MATLAB structure"),
    ("Time", "input", "Current simulation time nonnegative scalar"),
    ("Clustered detections", "output", "Clustered object detections Simulink bus containing MATLAB structure"),
    ("Tracks", "output", "Object tracks Simulink bus containing MATLAB structure"),
    ("Detections", "output", "Unclustered object detections Simulink bus containing MATLAB structure"),
    ("Configuration", "output", "Current sensor configuration Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Unique identifier of sensor", "Unique identifier of sensor", "Unique sensor identifier", "value", "0"),
    ("Update rate (Hz)", "Update rate (Hz)", "Sensor update rate", "value", "10"),
    ("Translation [ X, Y, Z ] relative to ego origin (m)", "Translation [ X, Y, Z ] relative to ego origin (m)", "Mounting location of radar on platform", "value", "[3.4,0,0.2]"),
    ("Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)", "Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)", "Mounting rotation angles of radar", "value", "[0 0 0]"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "Enable radar to measure target elevation angles", "toggle", "off"),
    ("Enable range rate measurements", "Enable range rate measurements", "Enable radar to measure target range rates", "toggle", "on"),
    ("Add noise to measurements", "Add noise to measurements", "Enable addition of noise to radar sensor measurements", "toggle", "on"),
    ("Enable false reports", "Enable false reports", "Enable creating false alarm radar detections", "toggle", "on"),
    ("Enable occlusion", "Enable occlusion", "Enable line-of-sight occlusion", "toggle", "on"),
    ("Enable ghosts", "Enable ghosts", "Enable ghost targets", "toggle", "off"),
    ("Maximum number of target reports", "Maximum number of target reports", "Maximum number of detections or tracks", "value", "50"),
    ("Target reporting format", "Target reporting format", "Format of generated target reports", "choice", "Clustered detections"),
    ("Coordinate system", "Coordinate system", "Coordinate system of reported detections", "choice", "Body"),
    ("Source of target truth time", "Source of target truth time", "Source of target truth time", "choice", "Auto"),
    ("Enable INS", "Enable INS", "Enable INS input port", "toggle", "off"),
    ("Source of output target report bus name", "Source of output target report bus name", "Source of output target report bus name", "choice", "Auto"),
    ("Specify an output target report bus name", "Specify an output target report bus name", "Name of target report output bus", "choice", "BusRadarDataGenerator"),
    ("Enable radar configuration output", "Enable radar configuration output", "Enable radar configuration output", "toggle", "off"),
    ("Source of output config bus name", "Source of output config bus name", "Source of output config bus name", "choice", "Auto"),
    ("Specify an output config bus name", "Specify an output config bus name", "Name of target report output bus", "choice", "BusRadarDataGeneratorConfig"),
    ("Azimuth resolution (deg)", "Azimuth resolution (deg)", "Azimuth resolution of radar", "value", "4"),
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
    ("Filter initialization function name", "Filter initialization function name", "Kalman filter initialization function", "choice", "initcvekf"),
    ("M and N for the M-out-of-N confirmation", "M and N for the M-out-of-N confirmation", "Threshold for track confirmation", "value", "[2 3]"),
    ("P and R for the P-out-of-R deletion", "P and R for the P-out-of-R deletion", "Threshold for track deletion", "value", "[5 5]"),
    ("Random number generation", "Random number generation", "Method to specify random number generator seed", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "Random number generator seed", "value", "0"),
    ("Target profiles definition", "Target profiles definition", "Method to specify target profiles From Scenario", "value", "Reader block"),
    ("MATLAB expression for target profiles", "MATLAB expression for target profiles", "MATLAB expression for target profiles", "value", None),
    ("Unique target identifiers", "Unique target identifiers", "Scenario-defined target identifier", "value", "[]"),
    ("Target classification identifiers", "Target classification identifiers", "User-defined classification identifier", "value", "0"),
    ("Length of target cuboids (m)", "Length of target cuboids (m)", "Length of target cuboids", "value", "4.7"),
    ("Width of target cuboids (m)", "Width of target cuboids (m)", "Width of target cuboids", "value", "1.8"),
    ("Height of heights cuboids (m)", "Height of heights cuboids (m)", "Height of actor cuboids", "value", "1.4"),
    ("Rotational center of target cuboids (m)", "Rotational center of target cuboids (m)", "Rotational center of target cuboids", "value", "（[-1.35, 0, 0]）"),
    ("Target signatures", "Target signatures", "Target signatures cell array", "value", None),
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
    # Unique identifier of sensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Unique identifier of sensor")
    if _v in (None, ''):
        parts.append("Unique sensor identifier = 0")
    else:
        parts.append("Unique sensor identifier = " + _one(_v))
    # Update rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Update rate (Hz)")
    if _v in (None, ''):
        parts.append("Sensor update rate = 10")
    else:
        parts.append("Sensor update rate = " + _one(_v))
    # Translation [ X, Y, Z ] relative to ego origin (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Translation [ X, Y, Z ] relative to ego origin (m)")
    if _v in (None, ''):
        parts.append("Mounting location of radar on platform = [3.4,0,0.2]")
    else:
        parts.append("Mounting location of radar on platform = " + _one(_v))
    # Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)")
    if _v in (None, ''):
        parts.append("Mounting rotation angles of radar = [0 0 0]")
    else:
        parts.append("Mounting rotation angles of radar = " + _one(_v))
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("Enable radar to measure target elevation angles = off")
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
    # Add noise to measurements：开关量，if/else 分支
    _v = _get(values, "Add noise to measurements")
    if _v is None:
        parts.append("Enable addition of noise to radar sensor measurements = on")
    elif _on(_v):
        parts.append("Enable addition of noise to radar sensor measurements = on")
    else:
        parts.append("Enable addition of noise to radar sensor measurements = off")
    # Enable false reports：开关量，if/else 分支
    _v = _get(values, "Enable false reports")
    if _v is None:
        parts.append("Enable creating false alarm radar detections = on")
    elif _on(_v):
        parts.append("Enable creating false alarm radar detections = on")
    else:
        parts.append("Enable creating false alarm radar detections = off")
    # Enable occlusion：开关量，if/else 分支
    _v = _get(values, "Enable occlusion")
    if _v is None:
        parts.append("Enable line-of-sight occlusion = on")
    elif _on(_v):
        parts.append("Enable line-of-sight occlusion = on")
    else:
        parts.append("Enable line-of-sight occlusion = off")
    # Enable ghosts：开关量，if/else 分支
    _v = _get(values, "Enable ghosts")
    if _v is None:
        parts.append("Enable ghost targets = off")
    elif _on(_v):
        parts.append("Enable ghost targets = on")
    else:
        parts.append("Enable ghost targets = off")
    # Maximum number of target reports：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of target reports")
    if _v in (None, ''):
        parts.append("Maximum number of detections or tracks = 50")
    else:
        parts.append("Maximum number of detections or tracks = " + _one(_v))
    # Target reporting format：选择量，按文档取值分支
    _v = _get(values, "Target reporting format")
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
    # Coordinate system：选择量，按文档取值分支
    _v = _get(values, "Coordinate system")
    if _v is None:
        parts.append("Coordinate system of reported detections = Body")
    elif _same(_v, "Body"):
        parts.append("Coordinate system of reported detections = Body")
    elif _same(_v, "Sensor rectangular"):
        parts.append("Coordinate system of reported detections = Sensor rectangular")
    elif _same(_v, "Sensor spherical"):
        parts.append("Coordinate system of reported detections = Sensor spherical")
    elif _same(_v, "Scenario"):
        parts.append("Coordinate system of reported detections = Scenario")
    else:
        parts.append("Coordinate system of reported detections = " + _one(_v))
    # Source of target truth time：选择量，按文档取值分支
    _v = _get(values, "Source of target truth time")
    if _v is None:
        parts.append("Source of target truth time = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of target truth time = Auto")
    elif _same(_v, "Input port"):
        parts.append("Source of target truth time = Input port")
    else:
        parts.append("Source of target truth time = " + _one(_v))
    # Enable INS：开关量，if/else 分支
    _v = _get(values, "Enable INS")
    if _v is None:
        parts.append("Enable INS input port = off")
    elif _on(_v):
        parts.append("Enable INS input port = on")
    else:
        parts.append("Enable INS input port = off")
    # Source of output target report bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output target report bus name")
    if _v is None:
        parts.append("Source of output target report bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output target report bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output target report bus name = Property")
    else:
        parts.append("Source of output target report bus name = " + _one(_v))
    # Specify an output target report bus name：选择量，按文档取值分支
    _v = _get(values, "Specify an output target report bus name")
    if _v is None:
        parts.append("Name of target report output bus = BusRadarDataGenerator")
    elif _same(_v, "BusRadarDataGenerator"):
        parts.append("Name of target report output bus = BusRadarDataGenerator")
    elif _same(_v, "valid bus name"):
        parts.append("Name of target report output bus = valid bus name")
    else:
        parts.append("Name of target report output bus = " + _one(_v))
    # Enable radar configuration output：开关量，if/else 分支
    _v = _get(values, "Enable radar configuration output")
    if _v is None:
        parts.append("Enable radar configuration output = off")
    elif _on(_v):
        parts.append("Enable radar configuration output = on")
    else:
        parts.append("Enable radar configuration output = off")
    # Source of output config bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output config bus name")
    if _v is None:
        parts.append("Source of output config bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output config bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output config bus name = Property")
    else:
        parts.append("Source of output config bus name = " + _one(_v))
    # Specify an output config bus name：选择量，按文档取值分支
    _v = _get(values, "Specify an output config bus name")
    if _v is None:
        parts.append("Name of target report output bus = BusRadarDataGeneratorConfig")
    elif _same(_v, "BusRadarDataGeneratorConfig"):
        parts.append("Name of target report output bus = BusRadarDataGeneratorConfig")
    elif _same(_v, "valid bus name"):
        parts.append("Name of target report output bus = valid bus name")
    else:
        parts.append("Name of target report output bus = " + _one(_v))
    # Azimuth resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth resolution (deg)")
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
    # Filter initialization function name：选择量，按文档取值分支
    _v = _get(values, "Filter initialization function name")
    if _v is None:
        parts.append("Kalman filter initialization function = initcvekf")
    elif _same(_v, "initcvekf"):
        parts.append("Kalman filter initialization function = initcvekf")
    elif _same(_v, "function handle"):
        parts.append("Kalman filter initialization function = function handle")
    else:
        parts.append("Kalman filter initialization function = " + _one(_v))
    # M and N for the M-out-of-N confirmation：要填值或数据，取实例值或占位符
    _v = _get(values, "M and N for the M-out-of-N confirmation")
    if _v in (None, ''):
        parts.append("Threshold for track confirmation = [2 3]")
    else:
        parts.append("Threshold for track confirmation = " + _one(_v))
    # P and R for the P-out-of-R deletion：要填值或数据，取实例值或占位符
    _v = _get(values, "P and R for the P-out-of-R deletion")
    if _v in (None, ''):
        parts.append("Threshold for track deletion = [5 5]")
    else:
        parts.append("Threshold for track deletion = " + _one(_v))
    # Random number generation：选择量，按文档取值分支
    _v = _get(values, "Random number generation")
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
    # Target profiles definition：要填值或数据，取实例值或占位符
    _v = _get(values, "Target profiles definition")
    if _v in (None, ''):
        parts.append("Method to specify target profiles From Scenario = Reader block")
    else:
        parts.append("Method to specify target profiles From Scenario = " + _one(_v))
    # MATLAB expression for target profiles：要填值或数据，取实例值或占位符
    _v = _get(values, "MATLAB expression for target profiles")
    if _v not in (None, ''):
        parts.append("MATLAB expression for target profiles = " + _one(_v))
    # Unique target identifiers：要填值或数据，取实例值或占位符
    _v = _get(values, "Unique target identifiers")
    if _v in (None, ''):
        parts.append("Scenario-defined target identifier = []")
    else:
        parts.append("Scenario-defined target identifier = " + _one(_v))
    # Target classification identifiers：要填值或数据，取实例值或占位符
    _v = _get(values, "Target classification identifiers")
    if _v in (None, ''):
        parts.append("User-defined classification identifier = 0")
    else:
        parts.append("User-defined classification identifier = " + _one(_v))
    # Length of target cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Length of target cuboids (m)")
    if _v in (None, ''):
        parts.append("Length of target cuboids = 4.7")
    else:
        parts.append("Length of target cuboids = " + _one(_v))
    # Width of target cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Width of target cuboids (m)")
    if _v in (None, ''):
        parts.append("Width of target cuboids = 1.8")
    else:
        parts.append("Width of target cuboids = " + _one(_v))
    # Height of heights cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height of heights cuboids (m)")
    if _v in (None, ''):
        parts.append("Height of actor cuboids = 1.4")
    else:
        parts.append("Height of actor cuboids = " + _one(_v))
    # Rotational center of target cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational center of target cuboids (m)")
    if _v in (None, ''):
        parts.append("Rotational center of target cuboids = （[-1.35, 0, 0]）")
    else:
        parts.append("Rotational center of target cuboids = " + _one(_v))
    # Target signatures：要填值或数据，取实例值或占位符
    _v = _get(values, "Target signatures")
    if _v not in (None, ''):
        parts.append("Target signatures cell array = " + _one(_v))

