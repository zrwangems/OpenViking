# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Lidar Toolbox/Lidar_Sensor.md
"""块描述：lidarsimulink.internal.LidarSensorBlock（Lidar Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "lidarsimulink.internal.LidarSensorBlock"
TITLE = "Lidar Sensor"
TOOLBOX = "Lidar Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Lidar Toolbox/Lidar_Sensor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate lidar point cloud data for a scene"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Lidar Sensor block generates point cloud data from the measurements recorded by a lidar sensor mounted on an ego vehicle. The generated data is in the ego vehicle coordinate system."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("ActorPoses", "input", "Actor poses Simulink bus containing MATLAB ® structure"),
    ("IsValid", "output", "Valid simulation time 0 | 1"),
    ("Location", "output", "Location values of points M -by- N -by-3 matrix"),
    ("Intensity", "output", "Intensity values of points M -by- N matrix"),
    ("Clusters", "output", "Classification data of actors M -by- N -by-3 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Unique identifier of sensor", "Unique identifier of sensor", "Unique sensor identifier", "value", "1"),
    ("Required interval between sensor updates (s)", "Required interval between sensor updates (s)", "Required time interval between sensor updates", "value", "0.1"),
    ("Sensor model to choose typical values", "Sensor model to choose typical values", "Name of sensor model", "value", "Custom"),
    ("Position [X Y Height] (m)", "Position [X Y Height] (m)", "Sensor center position", "value", "[1.5 0 1.6]"),
    ("Orientation [Roll Pitch Yaw] (deg)", "Orientation [Roll Pitch Yaw] (deg)", "Sensor orientation", "value", "[0 0 0]"),
    ("MATLAB or Model workspace Actor profiles variable name", "MATLAB or Model workspace Actor profiles variable name", "Variable name for actor profiles", "choice", "actor_profiles"),
    ("ActorID of the host vehicle", "ActorID of the host vehicle", "Actor", "value", "ID of ego vehicle 1"),
    ("Coordinate system to report point cloud data", "Coordinate system to report point cloud data", "Coordinate system of reported detections", "choice", "World"),
    ("Maximum detection range of sensor (m)", "Maximum detection range of sensor (m)", "Maximum detection range", "value", "120"),
    ("Azimuth limits (deg)", "Azimuth limits (deg)", "Azimuth limits of lidar sensor", "value", "[-180 180]"),
    ("Azimuth resolution (deg)", "Azimuth resolution (deg)", "Azimuthal resolution of lidar sensor", "value", "0.16"),
    ("Use elevation angles", "Use elevation angles", "Use custom elevation angles", "toggle", "off"),
    ("Elevation angles (deg)", "Elevation angles (deg)", "Elevation angles of lidar sensor N -element real-valued vector", "value", None),
    ("Elevation limits (deg)", "Elevation limits (deg)", "Elevation limits of lidar sensor", "value", "[-20 20]"),
    ("Elevation resolution (deg)", "Elevation resolution (deg)", "Elevation resolution of lidar sensor", "value", "1.25"),
    ("Add noise to measurements", "Add noise to measurements", "Add noise to measurements", "toggle", "on"),
    ("Range accuracy (m)", "Range accuracy (m)", "Accuracy of sensor range measurement", "value", "0.002"),
    ("Fog visibility in meters", "Fog visibility in meters", "Visible distance in fog", "value", "1000"),
    ("Rainrate in mm/hour", "Rainrate in mm/hour", "Rate of rainfall", "value", "0"),
    ("Simulate Motion Distortion", "Simulate Motion Distortion", "Simulate motion distortion", "toggle", "off"),
    ("Laser firing time (s)", "Laser firing time (s)", "Firing times of lasers in lidar sensor", "value", "[]"),
    ("Material attribute information in JSON format", "Material attribute information in JSON format", "Material attribute information in", "value", None),
    ("Edit JSON text to add, remove, or modify material attributes", "Edit JSON text to add, remove, or modify material attributes", "Edit JSON text to add, remove, or modify material attributes", "toggle", "off"),
    ("Output intensity port", "Output intensity port", "Output intensity values of points", "toggle", "on"),
    ("Output clusters port", "Output clusters port", "Output segmentation values of points", "toggle", "on"),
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
        parts.append("Unique sensor identifier = 1")
    else:
        parts.append("Unique sensor identifier = " + _one(_v))
    # Required interval between sensor updates (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Required interval between sensor updates (s)")
    if _v in (None, ''):
        parts.append("Required time interval between sensor updates = 0.1")
    else:
        parts.append("Required time interval between sensor updates = " + _one(_v))
    # Sensor model to choose typical values：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor model to choose typical values")
    if _v in (None, ''):
        parts.append("Name of sensor model = Custom")
    else:
        parts.append("Name of sensor model = " + _one(_v))
    # Position [X Y Height] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position [X Y Height] (m)")
    if _v in (None, ''):
        parts.append("Sensor center position = [1.5 0 1.6]")
    else:
        parts.append("Sensor center position = " + _one(_v))
    # Orientation [Roll Pitch Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Orientation [Roll Pitch Yaw] (deg)")
    if _v in (None, ''):
        parts.append("Sensor orientation = [0 0 0]")
    else:
        parts.append("Sensor orientation = " + _one(_v))
    # MATLAB or Model workspace Actor profiles variable name：选择量，按文档取值分支
    _v = _get(values, "MATLAB or Model workspace Actor profiles variable name")
    if _v is None:
        parts.append("Variable name for actor profiles = actor_profiles")
    elif _same(_v, "actor_profiles"):
        parts.append("Variable name for actor profiles = actor_profiles")
    elif _same(_v, "valid variable name"):
        parts.append("Variable name for actor profiles = valid variable name")
    else:
        parts.append("Variable name for actor profiles = " + _one(_v))
    # ActorID of the host vehicle：要填值或数据，取实例值或占位符
    _v = _get(values, "ActorID of the host vehicle")
    if _v in (None, ''):
        parts.append("Actor = ID of ego vehicle 1")
    else:
        parts.append("Actor = " + _one(_v))
    # Coordinate system to report point cloud data：选择量，按文档取值分支
    _v = _get(values, "Coordinate system to report point cloud data")
    if _v is None:
        parts.append("Coordinate system of reported detections = World")
    elif _same(_v, "World"):
        parts.append("Coordinate system of reported detections = World")
    elif _same(_v, "Sensor"):
        parts.append("Coordinate system of reported detections = Sensor")
    elif _same(_v, "Host"):
        parts.append("Coordinate system of reported detections = Host")
    else:
        parts.append("Coordinate system of reported detections = " + _one(_v))
    # Maximum detection range of sensor (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum detection range of sensor (m)")
    if _v in (None, ''):
        parts.append("Maximum detection range = 120")
    else:
        parts.append("Maximum detection range = " + _one(_v))
    # Azimuth limits (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth limits (deg)")
    if _v in (None, ''):
        parts.append("Azimuth limits of lidar sensor = [-180 180]")
    else:
        parts.append("Azimuth limits of lidar sensor = " + _one(_v))
    # Azimuth resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth resolution (deg)")
    if _v in (None, ''):
        parts.append("Azimuthal resolution of lidar sensor = 0.16")
    else:
        parts.append("Azimuthal resolution of lidar sensor = " + _one(_v))
    # Use elevation angles：开关量，if/else 分支
    _v = _get(values, "Use elevation angles")
    if _v is None:
        parts.append("Use custom elevation angles = off")
    elif _on(_v):
        parts.append("Use custom elevation angles = on")
    else:
        parts.append("Use custom elevation angles = off")
    # Elevation angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles (deg)")
    if _v not in (None, ''):
        parts.append("Elevation angles of lidar sensor N -element real-valued vector = " + _one(_v))
    # Elevation limits (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation limits (deg)")
    if _v in (None, ''):
        parts.append("Elevation limits of lidar sensor = [-20 20]")
    else:
        parts.append("Elevation limits of lidar sensor = " + _one(_v))
    # Elevation resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution (deg)")
    if _v in (None, ''):
        parts.append("Elevation resolution of lidar sensor = 1.25")
    else:
        parts.append("Elevation resolution of lidar sensor = " + _one(_v))
    # Add noise to measurements：开关量，if/else 分支
    _v = _get(values, "Add noise to measurements")
    if _v is None:
        parts.append("Add noise to measurements = on")
    elif _on(_v):
        parts.append("Add noise to measurements = on")
    else:
        parts.append("Add noise to measurements = off")
    # Range accuracy (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range accuracy (m)")
    if _v in (None, ''):
        parts.append("Accuracy of sensor range measurement = 0.002")
    else:
        parts.append("Accuracy of sensor range measurement = " + _one(_v))
    # Fog visibility in meters：要填值或数据，取实例值或占位符
    _v = _get(values, "Fog visibility in meters")
    if _v in (None, ''):
        parts.append("Visible distance in fog = 1000")
    else:
        parts.append("Visible distance in fog = " + _one(_v))
    # Rainrate in mm/hour：要填值或数据，取实例值或占位符
    _v = _get(values, "Rainrate in mm/hour")
    if _v in (None, ''):
        parts.append("Rate of rainfall = 0")
    else:
        parts.append("Rate of rainfall = " + _one(_v))
    # Simulate Motion Distortion：开关量，if/else 分支
    _v = _get(values, "Simulate Motion Distortion")
    if _v is None:
        parts.append("Simulate motion distortion = off")
    elif _on(_v):
        parts.append("Simulate motion distortion = on")
    else:
        parts.append("Simulate motion distortion = off")
    # Laser firing time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Laser firing time (s)")
    if _v in (None, ''):
        parts.append("Firing times of lasers in lidar sensor = []")
    else:
        parts.append("Firing times of lasers in lidar sensor = " + _one(_v))
    # Material attribute information in JSON format：要填值或数据，取实例值或占位符
    _v = _get(values, "Material attribute information in JSON format")
    if _v not in (None, ''):
        parts.append("Material attribute information in = " + _one(_v))
    # Edit JSON text to add, remove, or modify material attributes：开关量，if/else 分支
    _v = _get(values, "Edit JSON text to add, remove, or modify material attributes")
    if _v is None:
        parts.append("Edit JSON text to add, remove, or modify material attributes = off")
    elif _on(_v):
        parts.append("Edit JSON text to add, remove, or modify material attributes = on")
    else:
        parts.append("Edit JSON text to add, remove, or modify material attributes = off")
    # Output intensity port：开关量，if/else 分支
    _v = _get(values, "Output intensity port")
    if _v is None:
        parts.append("Output intensity values of points = on")
    elif _on(_v):
        parts.append("Output intensity values of points = on")
    else:
        parts.append("Output intensity values of points = off")
    # Output clusters port：开关量，if/else 分支
    _v = _get(values, "Output clusters port")
    if _v is None:
        parts.append("Output segmentation values of points = on")
    elif _on(_v):
        parts.append("Output segmentation values of points = on")
    else:
        parts.append("Output segmentation values of points = off")

