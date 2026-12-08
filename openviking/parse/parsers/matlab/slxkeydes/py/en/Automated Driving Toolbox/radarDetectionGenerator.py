# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Radar_Detection_Generator.md
"""块描述：radarDetectionGenerator（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "radarDetectionGenerator"
TITLE = "Radar Detection Generator"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Radar_Detection_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Create detection objects from radar measurements"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Radar Detection Generator block generates detections from radar measurements taken by a radar sensor mounted on an ego vehicle."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Actors", "input", "Scenario actor poses Simulink bus containing MATLAB ® structure"),
    ("Detections", "output", "Detections Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Unique identifier of sensor", "Unique identifier of sensor", "Unique sensor identifier", "value", "1"),
    ("Required interval between sensor updates (s)", "Required interval between sensor updates (s)", "Required time interval", "value", "0.1"),
    ("Sensor's (x,y) position (m)", "Sensor's (x,y) position (m)", "Location of the radar sensor center", "value", "[3.4 0]"),
    ("Sensor's height (m)", "Sensor's height (m)", "Radar sensor height above the ground plane", "value", "0.2"),
    ("Yaw angle of sensor mounted on ego vehicle (deg)", "Yaw angle of sensor mounted on ego vehicle (deg)", "Yaw angle of sensor", "value", "0"),
    ("Pitch angle of sensor mounted on ego vehicle (deg)", "Pitch angle of sensor mounted on ego vehicle (deg)", "Pitch angle of sensor", "value", "0"),
    ("Roll angle of sensor mounted on ego vehicle (deg)", "Roll angle of sensor mounted on ego vehicle (deg)", "Roll angle of sensor", "value", "0"),
    ("Source of output bus name", "Source of output bus name", "Source of output bus name", "choice", "Auto"),
    ("Specify an output bus name", "Specify an output bus name", "Name of output bus no default", "value", None),
    ("Maximum number of reported detections", "Maximum number of reported detections", "Maximum number of reported detections", "value", "50"),
    ("Coordinate system used to report detections", "Coordinate system used to report detections", "Coordinate system of reported detections Ego", "choice", "Cartesian"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
    ("Azimuthal resolution of radar (deg)", "Azimuthal resolution of radar (deg)", "Azimuth resolution of radar", "value", "4.0"),
    ("Elevation resolution of radar (deg)", "Elevation resolution of radar (deg)", "Elevation resolution of radar", "value", "10.0"),
    ("Range resolution of radar (m)", "Range resolution of radar (m)", "Range resolution of radar", "value", "2.5"),
    ("Range rate resolution of radar (m/s)", "Range rate resolution of radar (m/s)", "Range rate resolution of the radar", "value", "0.5"),
    ("Fractional azimuthal bias component of radar", "Fractional azimuthal bias component of radar", "Azimuth bias fraction", "value", "0.1"),
    ("Fractional elevation bias component of radar", "Fractional elevation bias component of radar", "Elevation bias fraction", "value", "0.1"),
    ("Fractional range bias component of radar", "Fractional range bias component of radar", "Range bias fraction", "value", "0.05"),
    ("Fractional range rate bias component of radar", "Fractional range rate bias component of radar", "Range rate bias fraction of the radar", "value", "0.05"),
    ("Total angular field of view for radar (deg)", "Total angular field of view for radar (deg)", "Field of view of radar sensor", "value", "[20 5]"),
    ("Maximum detection range (m)", "Maximum detection range (m)", "Maximum detection range", "value", "150"),
    ("Minimum and maximum range rates that can be reported", "Minimum and maximum range rates that can be reported", "Minimum and maximum detection range rates", "value", "[-100 100]"),
    ("Detection probability", "Detection probability", "Probability of detecting a target", "value", "0.9"),
    ("Rate at which false alarms are reported", "Rate at which false alarms are reported", "False alarm rate", "value", "1e-6"),
    ("Range where detection probability is achieved (m):", "Range where detection probability is achieved (m):", "Reference range for given probability of detection", "value", "100"),
    ("Radar cross section at which detection probability is achieved (dBsm)", "Radar cross section at which detection probability is achieved (dBsm)", "Reference radar cross-section for given probability of detection", "value", "0.0"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "Enable radar to measure elevation", "toggle", "off"),
    ("Enable range rate measurements", "Enable range rate measurements", "Enable radar to measure range rate", "toggle", "on"),
    ("Add noise to measurements", "Add noise to measurements", "Enable adding noise to radar sensor measurements", "toggle", "on"),
    ("Enable false detections", "Enable false detections", "Enable creating false alarm radar detections", "toggle", "on"),
    ("Enable occlusion", "Enable occlusion", "Enable line-of-sight occlusion", "toggle", "on"),
    ("Select method to specify initial seed", "Select method to specify initial seed", "Method to specify random number generator seed", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "Random number generator seed", "value", "0"),
    ("Select method to specify actor profiles", "Select method to specify actor profiles", "Method to specify actor profiles From Scenario", "value", "Reader block"),
    ("MATLAB expression for actor profiles", "MATLAB expression for actor profiles", "MATLAB expression for actor profiles", "value", "struct('ClassID',0,'Length',4.7,'Width',1.8,'Height',1.4,'OriginOffset',[-1.35,0,0])"),
    ("Unique identifier for actors", "Unique identifier for actors", "Scenario-defined actor identifier", "value", "[]"),
    ("User-defined integer to classify actors", "User-defined integer to classify actors", "User-defined classification identifier", "value", "0"),
    ("Length of actors cuboids (m)", "Length of actors cuboids (m)", "Length of cuboid", "value", "4.7"),
    ("Width of actors cuboids (m)", "Width of actors cuboids (m)", "Width of cuboid", "value", "4.7"),
    ("Height of actors cuboids (m)", "Height of actors cuboids (m)", "Height of cuboid", "value", "4.7"),
    ("Rotational center of actors from bottom center (m)", "Rotational center of actors from bottom center (m)", "Rotational center of the actor （", "value", "[ -1.35, 0, 0 ] ）"),
    ("Radar cross section pattern (dBsm)", "Radar cross section pattern (dBsm)", "Radar cross-section", "value", "（[10,10;10,10]）"),
    ("Azimuth angles defining RCSPattern (deg)", "Azimuth angles defining RCSPattern (deg)", "Azimuth angles of radar cross-section pattern", "value", "（[-180 180]）"),
    ("Elevation angles defining RCSPattern (deg)", "Elevation angles defining RCSPattern (deg)", "Elevation angles of radar cross-section pattern", "value", "（[-90 90]）"),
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
        parts.append("Required time interval = 0.1")
    else:
        parts.append("Required time interval = " + _one(_v))
    # Sensor's (x,y) position (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor's (x,y) position (m)")
    if _v in (None, ''):
        parts.append("Location of the radar sensor center = [3.4 0]")
    else:
        parts.append("Location of the radar sensor center = " + _one(_v))
    # Sensor's height (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor's height (m)")
    if _v in (None, ''):
        parts.append("Radar sensor height above the ground plane = 0.2")
    else:
        parts.append("Radar sensor height above the ground plane = " + _one(_v))
    # Yaw angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("Yaw angle of sensor = 0")
    else:
        parts.append("Yaw angle of sensor = " + _one(_v))
    # Pitch angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("Pitch angle of sensor = 0")
    else:
        parts.append("Pitch angle of sensor = " + _one(_v))
    # Roll angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("Roll angle of sensor = 0")
    else:
        parts.append("Roll angle of sensor = " + _one(_v))
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("Source of output bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output bus name = Property")
    else:
        parts.append("Source of output bus name = " + _one(_v))
    # Specify an output bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify an output bus name")
    if _v not in (None, ''):
        parts.append("Name of output bus no default = " + _one(_v))
    # Maximum number of reported detections：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of reported detections")
    if _v in (None, ''):
        parts.append("Maximum number of reported detections = 50")
    else:
        parts.append("Maximum number of reported detections = " + _one(_v))
    # Coordinate system used to report detections：选择量，按文档取值分支
    _v = _get(values, "Coordinate system used to report detections")
    if _v is None:
        parts.append("Coordinate system of reported detections Ego = Cartesian")
    elif _same(_v, "Cartesian"):
        parts.append("Coordinate system of reported detections Ego = Cartesian")
    elif _same(_v, "Sensor Cartesian"):
        parts.append("Coordinate system of reported detections Ego = Sensor Cartesian")
    elif _same(_v, "Sensor Spherical"):
        parts.append("Coordinate system of reported detections Ego = Sensor Spherical")
    else:
        parts.append("Coordinate system of reported detections Ego = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))
    # Azimuthal resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("Azimuth resolution of radar = 4.0")
    else:
        parts.append("Azimuth resolution of radar = " + _one(_v))
    # Elevation resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("Elevation resolution of radar = 10.0")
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
    # Fractional azimuthal bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional azimuthal bias component of radar")
    if _v in (None, ''):
        parts.append("Azimuth bias fraction = 0.1")
    else:
        parts.append("Azimuth bias fraction = " + _one(_v))
    # Fractional elevation bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional elevation bias component of radar")
    if _v in (None, ''):
        parts.append("Elevation bias fraction = 0.1")
    else:
        parts.append("Elevation bias fraction = " + _one(_v))
    # Fractional range bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range bias component of radar")
    if _v in (None, ''):
        parts.append("Range bias fraction = 0.05")
    else:
        parts.append("Range bias fraction = " + _one(_v))
    # Fractional range rate bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range rate bias component of radar")
    if _v in (None, ''):
        parts.append("Range rate bias fraction of the radar = 0.05")
    else:
        parts.append("Range rate bias fraction of the radar = " + _one(_v))
    # Total angular field of view for radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Total angular field of view for radar (deg)")
    if _v in (None, ''):
        parts.append("Field of view of radar sensor = [20 5]")
    else:
        parts.append("Field of view of radar sensor = " + _one(_v))
    # Maximum detection range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum detection range (m)")
    if _v in (None, ''):
        parts.append("Maximum detection range = 150")
    else:
        parts.append("Maximum detection range = " + _one(_v))
    # Minimum and maximum range rates that can be reported：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum and maximum range rates that can be reported")
    if _v in (None, ''):
        parts.append("Minimum and maximum detection range rates = [-100 100]")
    else:
        parts.append("Minimum and maximum detection range rates = " + _one(_v))
    # Detection probability：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability")
    if _v in (None, ''):
        parts.append("Probability of detecting a target = 0.9")
    else:
        parts.append("Probability of detecting a target = " + _one(_v))
    # Rate at which false alarms are reported：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate at which false alarms are reported")
    if _v in (None, ''):
        parts.append("False alarm rate = 1e-6")
    else:
        parts.append("False alarm rate = " + _one(_v))
    # Range where detection probability is achieved (m):：要填值或数据，取实例值或占位符
    _v = _get(values, "Range where detection probability is achieved (m):")
    if _v in (None, ''):
        parts.append("Reference range for given probability of detection = 100")
    else:
        parts.append("Reference range for given probability of detection = " + _one(_v))
    # Radar cross section at which detection probability is achieved (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar cross section at which detection probability is achieved (dBsm)")
    if _v in (None, ''):
        parts.append("Reference radar cross-section for given probability of detection = 0.0")
    else:
        parts.append("Reference radar cross-section for given probability of detection = " + _one(_v))
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("Enable radar to measure elevation = off")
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
    # Add noise to measurements：开关量，if/else 分支
    _v = _get(values, "Add noise to measurements")
    if _v is None:
        parts.append("Enable adding noise to radar sensor measurements = on")
    elif _on(_v):
        parts.append("Enable adding noise to radar sensor measurements = on")
    else:
        parts.append("Enable adding noise to radar sensor measurements = off")
    # Enable false detections：开关量，if/else 分支
    _v = _get(values, "Enable false detections")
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
    # Select method to specify actor profiles：要填值或数据，取实例值或占位符
    _v = _get(values, "Select method to specify actor profiles")
    if _v in (None, ''):
        parts.append("Method to specify actor profiles From Scenario = Reader block")
    else:
        parts.append("Method to specify actor profiles From Scenario = " + _one(_v))
    # MATLAB expression for actor profiles：要填值或数据，取实例值或占位符
    _v = _get(values, "MATLAB expression for actor profiles")
    if _v in (None, ''):
        parts.append("MATLAB expression for actor profiles = struct('ClassID',0,'Length',4.7,'Width',1.8,'Height',1.4,'OriginOffset',[-1.35,0,0])")
    else:
        parts.append("MATLAB expression for actor profiles = " + _one(_v))
    # Unique identifier for actors：要填值或数据，取实例值或占位符
    _v = _get(values, "Unique identifier for actors")
    if _v in (None, ''):
        parts.append("Scenario-defined actor identifier = []")
    else:
        parts.append("Scenario-defined actor identifier = " + _one(_v))
    # User-defined integer to classify actors：要填值或数据，取实例值或占位符
    _v = _get(values, "User-defined integer to classify actors")
    if _v in (None, ''):
        parts.append("User-defined classification identifier = 0")
    else:
        parts.append("User-defined classification identifier = " + _one(_v))
    # Length of actors cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Length of actors cuboids (m)")
    if _v in (None, ''):
        parts.append("Length of cuboid = 4.7")
    else:
        parts.append("Length of cuboid = " + _one(_v))
    # Width of actors cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Width of actors cuboids (m)")
    if _v in (None, ''):
        parts.append("Width of cuboid = 4.7")
    else:
        parts.append("Width of cuboid = " + _one(_v))
    # Height of actors cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height of actors cuboids (m)")
    if _v in (None, ''):
        parts.append("Height of cuboid = 4.7")
    else:
        parts.append("Height of cuboid = " + _one(_v))
    # Rotational center of actors from bottom center (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational center of actors from bottom center (m)")
    if _v in (None, ''):
        parts.append("Rotational center of the actor （ = [ -1.35, 0, 0 ] ）")
    else:
        parts.append("Rotational center of the actor （ = " + _one(_v))
    # Radar cross section pattern (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar cross section pattern (dBsm)")
    if _v in (None, ''):
        parts.append("Radar cross-section = （[10,10;10,10]）")
    else:
        parts.append("Radar cross-section = " + _one(_v))
    # Azimuth angles defining RCSPattern (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth angles defining RCSPattern (deg)")
    if _v in (None, ''):
        parts.append("Azimuth angles of radar cross-section pattern = （[-180 180]）")
    else:
        parts.append("Azimuth angles of radar cross-section pattern = " + _one(_v))
    # Elevation angles defining RCSPattern (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles defining RCSPattern (deg)")
    if _v in (None, ''):
        parts.append("Elevation angles of radar cross-section pattern = （[-90 90]）")
    else:
        parts.append("Elevation angles of radar cross-section pattern = " + _one(_v))

