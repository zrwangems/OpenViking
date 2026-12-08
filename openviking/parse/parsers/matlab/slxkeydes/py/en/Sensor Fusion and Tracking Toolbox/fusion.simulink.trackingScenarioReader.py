# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Sensor Fusion and Tracking Toolbox/Tracking Scenario and Sensor Models/Tracking_Scenario_Reader.md
"""块描述：fusion.simulink.trackingScenarioReader（Sensor Fusion and Tracking Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackingScenarioReader"
TITLE = "Tracking Scenario Reader"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Tracking Scenario and Sensor Models/Tracking_Scenario_Reader.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Read tracking scenario and generate simulation data"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Tracking Scenario Reader block reads a trackingScenario object or a Tracking Scenario Designer session file and outputs platform poses and simulation time."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Platform Poses", "input", "Platform pose information Simulink ® bus containing MATLAB ® structure"),
    ("Platforms", "output", "Information of platforms in the scenario Simulink bus containing MATLAB structure"),
    ("Simulation Time", "output", "Current simulation time nonnegative scalar"),
    ("Coverage Configurations", "output", "Coverage configurations in the scenario Simulink bus containing MATLAB structure"),
    ("Detections", "output", "Detection list Simulink bus containing MATLAB structure"),
    ("Sensor Configuratons", "output", "Sensor configurations in the scenario Simulink bus containing MATLAB structure"),
    ("Emissions", "output", "Radar and sonar emissions in the scenario Simulink bus containing MATLAB structure"),
    ("Emitter Configurations", "output", "Emitter configurations in the scenario Simulink bus containing MATLAB structure"),
    ("Point Clouds", "output", "Point clouds Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of scenario", "Source of scenario", "Source of tracking scenario", "choice", "trackingScenario"),
    ("Workspace variable name", "Workspace variable name", "Workspace variable name trackingScenario variable name", "value", None),
    ("Session file", "Session file", "Session file Tracking Scenario Designer session file name", "value", None),
    ("Source of platform pose", "Source of platform pose", "Source of platform pose", "choice", "Scenario"),
    ("Sample time (s)", "Sample time (s)", "Sample time of simulation", "value", "0.1"),
    ("Coordinate system to report platform poses", "Coordinate system to report platform poses", "Coordinate system to report platform poses", "choice", "Cartesian"),
    ("Include profiles information with platforms", "Include profiles information with platforms", "Include profiles information with platforms", "toggle", "off"),
    ("Detections", "Detections", "Enable detections output port", "toggle", "off"),
    ("Point clouds", "Point clouds", "Enable port clouds output port", "toggle", "off"),
    ("Emissions", "Emissions", "Enable emission output port", "toggle", "off"),
    ("Enable occlusion in emission propagation", "Enable occlusion in emission propagation", "Enable occlusion in emission propagation", "toggle", "on"),
    ("Coverage", "Coverage", "Enable coverage configurations output port", "toggle", "off"),
    ("Sensor", "Sensor", "Enable sensor configurations output port", "toggle", "off"),
    ("Emitter", "Emitter", "Enable emitter configurations output port", "toggle", "off"),
    ("Random number generation", "Random number generation", "Method to generate random number seed", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "Initial seed for randomization", "value", "0"),
    ("Source of platform bus name", "Source of platform bus name", "Source of name for platform poses bus", "choice", "Auto"),
    ("Specify platform bus name", "Specify platform bus name", "Specify platform bus name", "choice", "BusPlatforms"),
    ("Source of maximum number of platforms", "Source of maximum number of platforms", "Source of maximum number of platforms", "choice", "Auto"),
    ("Maximum number of platforms", "Maximum number of platforms", "Maximum number of platforms", "value", "50"),
    ("Source of detection bus name", "Source of detection bus name", "Source of name for detection bus", "choice", "Auto"),
    ("Specify detection bus name", "Specify detection bus name", "Specify detection bus name", "choice", "BusDetection"),
    ("Source of maximum number of detections", "Source of maximum number of detections", "Source of maximum number of platforms", "choice", "Auto"),
    ("Maximum number of detections", "Maximum number of detections", "Maximum number of detections", "value", "50"),
    ("Source of point cloud bus name", "Source of point cloud bus name", "Source of name for point cloud bus", "choice", "Auto"),
    ("Specify point cloud bus name", "Specify point cloud bus name", "Specify point cloud bus name", "choice", "BusPointCloud"),
    ("Maximum number of lidar sensors", "Maximum number of lidar sensors", "Maximum number of lidar sensors", "value", "10"),
    ("Source of maximum number of lidar sensors", "Source of maximum number of lidar sensors", "Source of maximum number of lidar sensors", "choice", "Auto"),
    ("Source of emission bus name", "Source of emission bus name", "Source of name for emission bus", "choice", "Auto"),
    ("Specify emission bus name", "Specify emission bus name", "Specify emission bus name", "choice", "BusEmission"),
    ("Source of maximum number of emissions", "Source of maximum number of emissions", "Source of maximum number of emissions", "choice", "Auto"),
    ("Maximum number of emissions", "Maximum number of emissions", "Maximum number of emissions", "value", "50"),
    ("Source of coverage configuration bus name", "Source of coverage configuration bus name", "Source of name for coverage configuration bus", "choice", "Auto"),
    ("Specify coverage configuration bus name", "Specify coverage configuration bus name", "Specify coverage configuration bus name", "choice", "BusCovConf"),
    ("Source of sensor configuration bus name", "Source of sensor configuration bus name", "Source of name for sensor configuration bus", "choice", "Auto"),
    ("Specify sensor configuration bus name", "Specify sensor configuration bus name", "Specify sensor configuration bus name", "choice", "BusSensorConf"),
    ("Source of emitter configuration bus name", "Source of emitter configuration bus name", "Source of name for emitter configuration bus", "choice", "Auto"),
    ("Specify emitter configuration bus name", "Specify emitter configuration bus name", "Specify emitter configuration bus name", "choice", "BusEmitterConf"),
    ("Source of maximum number of sensors", "Source of maximum number of sensors", "Source of maximum number of sensors", "choice", "Auto"),
    ("Maximum number of sensors", "Maximum number of sensors", "Maximum number of sensors", "value", "10"),
    ("Source of maximum number of emitters", "Source of maximum number of emitters", "Source of maximum number of emitters", "choice", "Auto"),
    ("Maximum number of emitters", "Maximum number of emitters", "Maximum number of emitters", "value", "10"),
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
    # Source of scenario：选择量，按文档取值分支
    _v = _get(values, "Source of scenario")
    if _v is None:
        parts.append("Source of tracking scenario = trackingScenario")
    elif _same(_v, "trackingScenario"):
        parts.append("Source of tracking scenario = trackingScenario")
    elif _same(_v, "Tracking Scenario Designer session file"):
        parts.append("Source of tracking scenario = Tracking Scenario Designer session file")
    else:
        parts.append("Source of tracking scenario = " + _one(_v))
    # Workspace variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Workspace variable name")
    if _v not in (None, ''):
        parts.append("Workspace variable name trackingScenario variable name = " + _one(_v))
    # Session file：要填值或数据，取实例值或占位符
    _v = _get(values, "Session file")
    if _v not in (None, ''):
        parts.append("Session file Tracking Scenario Designer session file name = " + _one(_v))
    # Source of platform pose：选择量，按文档取值分支
    _v = _get(values, "Source of platform pose")
    if _v is None:
        parts.append("Source of platform pose = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("Source of platform pose = Scenario")
    elif _same(_v, "Input port"):
        parts.append("Source of platform pose = Input port")
    else:
        parts.append("Source of platform pose = " + _one(_v))
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("Sample time of simulation = 0.1")
    else:
        parts.append("Sample time of simulation = " + _one(_v))
    # Coordinate system to report platform poses：选择量，按文档取值分支
    _v = _get(values, "Coordinate system to report platform poses")
    if _v is None:
        parts.append("Coordinate system to report platform poses = Cartesian")
    elif _same(_v, "Cartesian"):
        parts.append("Coordinate system to report platform poses = Cartesian")
    elif _same(_v, "Geodetic"):
        parts.append("Coordinate system to report platform poses = Geodetic")
    else:
        parts.append("Coordinate system to report platform poses = " + _one(_v))
    # Include profiles information with platforms：开关量，if/else 分支
    _v = _get(values, "Include profiles information with platforms")
    if _v is None:
        parts.append("Include profiles information with platforms = off")
    elif _on(_v):
        parts.append("Include profiles information with platforms = on")
    else:
        parts.append("Include profiles information with platforms = off")
    # Detections：开关量，if/else 分支
    _v = _get(values, "Detections")
    if _v is None:
        parts.append("Enable detections output port = off")
    elif _on(_v):
        parts.append("Enable detections output port = on")
    else:
        parts.append("Enable detections output port = off")
    # Point clouds：开关量，if/else 分支
    _v = _get(values, "Point clouds")
    if _v is None:
        parts.append("Enable port clouds output port = off")
    elif _on(_v):
        parts.append("Enable port clouds output port = on")
    else:
        parts.append("Enable port clouds output port = off")
    # Emissions：开关量，if/else 分支
    _v = _get(values, "Emissions")
    if _v is None:
        parts.append("Enable emission output port = off")
    elif _on(_v):
        parts.append("Enable emission output port = on")
    else:
        parts.append("Enable emission output port = off")
    # Enable occlusion in emission propagation：开关量，if/else 分支
    _v = _get(values, "Enable occlusion in emission propagation")
    if _v is None:
        parts.append("Enable occlusion in emission propagation = on")
    elif _on(_v):
        parts.append("Enable occlusion in emission propagation = on")
    else:
        parts.append("Enable occlusion in emission propagation = off")
    # Coverage：开关量，if/else 分支
    _v = _get(values, "Coverage")
    if _v is None:
        parts.append("Enable coverage configurations output port = off")
    elif _on(_v):
        parts.append("Enable coverage configurations output port = on")
    else:
        parts.append("Enable coverage configurations output port = off")
    # Sensor：开关量，if/else 分支
    _v = _get(values, "Sensor")
    if _v is None:
        parts.append("Enable sensor configurations output port = off")
    elif _on(_v):
        parts.append("Enable sensor configurations output port = on")
    else:
        parts.append("Enable sensor configurations output port = off")
    # Emitter：开关量，if/else 分支
    _v = _get(values, "Emitter")
    if _v is None:
        parts.append("Enable emitter configurations output port = off")
    elif _on(_v):
        parts.append("Enable emitter configurations output port = on")
    else:
        parts.append("Enable emitter configurations output port = off")
    # Random number generation：选择量，按文档取值分支
    _v = _get(values, "Random number generation")
    if _v is None:
        parts.append("Method to generate random number seed = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("Method to generate random number seed = Repeatable")
    elif _same(_v, "Not repeatable"):
        parts.append("Method to generate random number seed = Not repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("Method to generate random number seed = Specify seed")
    else:
        parts.append("Method to generate random number seed = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("Initial seed for randomization = 0")
    else:
        parts.append("Initial seed for randomization = " + _one(_v))
    # Source of platform bus name：选择量，按文档取值分支
    _v = _get(values, "Source of platform bus name")
    if _v is None:
        parts.append("Source of name for platform poses bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for platform poses bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for platform poses bus = Property")
    else:
        parts.append("Source of name for platform poses bus = " + _one(_v))
    # Specify platform bus name：选择量，按文档取值分支
    _v = _get(values, "Specify platform bus name")
    if _v is None:
        parts.append("Specify platform bus name = BusPlatforms")
    elif _same(_v, "BusPlatforms"):
        parts.append("Specify platform bus name = BusPlatforms")
    elif _same(_v, "valid bus name"):
        parts.append("Specify platform bus name = valid bus name")
    else:
        parts.append("Specify platform bus name = " + _one(_v))
    # Source of maximum number of platforms：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of platforms")
    if _v is None:
        parts.append("Source of maximum number of platforms = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of maximum number of platforms = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of platforms = Property")
    else:
        parts.append("Source of maximum number of platforms = " + _one(_v))
    # Maximum number of platforms：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of platforms")
    if _v in (None, ''):
        parts.append("Maximum number of platforms = 50")
    else:
        parts.append("Maximum number of platforms = " + _one(_v))
    # Source of detection bus name：选择量，按文档取值分支
    _v = _get(values, "Source of detection bus name")
    if _v is None:
        parts.append("Source of name for detection bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for detection bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for detection bus = Property")
    else:
        parts.append("Source of name for detection bus = " + _one(_v))
    # Specify detection bus name：选择量，按文档取值分支
    _v = _get(values, "Specify detection bus name")
    if _v is None:
        parts.append("Specify detection bus name = BusDetection")
    elif _same(_v, "BusDetection"):
        parts.append("Specify detection bus name = BusDetection")
    elif _same(_v, "valid bus name"):
        parts.append("Specify detection bus name = valid bus name")
    else:
        parts.append("Specify detection bus name = " + _one(_v))
    # Source of maximum number of detections：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of detections")
    if _v is None:
        parts.append("Source of maximum number of platforms = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of maximum number of platforms = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of platforms = Property")
    else:
        parts.append("Source of maximum number of platforms = " + _one(_v))
    # Maximum number of detections：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of detections")
    if _v in (None, ''):
        parts.append("Maximum number of detections = 50")
    else:
        parts.append("Maximum number of detections = " + _one(_v))
    # Source of point cloud bus name：选择量，按文档取值分支
    _v = _get(values, "Source of point cloud bus name")
    if _v is None:
        parts.append("Source of name for point cloud bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for point cloud bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for point cloud bus = Property")
    else:
        parts.append("Source of name for point cloud bus = " + _one(_v))
    # Specify point cloud bus name：选择量，按文档取值分支
    _v = _get(values, "Specify point cloud bus name")
    if _v is None:
        parts.append("Specify point cloud bus name = BusPointCloud")
    elif _same(_v, "BusPointCloud"):
        parts.append("Specify point cloud bus name = BusPointCloud")
    elif _same(_v, "valid bus name"):
        parts.append("Specify point cloud bus name = valid bus name")
    else:
        parts.append("Specify point cloud bus name = " + _one(_v))
    # Maximum number of lidar sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of lidar sensors")
    if _v in (None, ''):
        parts.append("Maximum number of lidar sensors = 10")
    else:
        parts.append("Maximum number of lidar sensors = " + _one(_v))
    # Source of maximum number of lidar sensors：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of lidar sensors")
    if _v is None:
        parts.append("Source of maximum number of lidar sensors = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of maximum number of lidar sensors = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of lidar sensors = Property")
    else:
        parts.append("Source of maximum number of lidar sensors = " + _one(_v))
    # Source of emission bus name：选择量，按文档取值分支
    _v = _get(values, "Source of emission bus name")
    if _v is None:
        parts.append("Source of name for emission bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for emission bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for emission bus = Property")
    else:
        parts.append("Source of name for emission bus = " + _one(_v))
    # Specify emission bus name：选择量，按文档取值分支
    _v = _get(values, "Specify emission bus name")
    if _v is None:
        parts.append("Specify emission bus name = BusEmission")
    elif _same(_v, "BusEmission"):
        parts.append("Specify emission bus name = BusEmission")
    elif _same(_v, "valid bus name"):
        parts.append("Specify emission bus name = valid bus name")
    else:
        parts.append("Specify emission bus name = " + _one(_v))
    # Source of maximum number of emissions：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of emissions")
    if _v is None:
        parts.append("Source of maximum number of emissions = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of maximum number of emissions = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of emissions = Property")
    else:
        parts.append("Source of maximum number of emissions = " + _one(_v))
    # Maximum number of emissions：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of emissions")
    if _v in (None, ''):
        parts.append("Maximum number of emissions = 50")
    else:
        parts.append("Maximum number of emissions = " + _one(_v))
    # Source of coverage configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Source of coverage configuration bus name")
    if _v is None:
        parts.append("Source of name for coverage configuration bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for coverage configuration bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for coverage configuration bus = Property")
    else:
        parts.append("Source of name for coverage configuration bus = " + _one(_v))
    # Specify coverage configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Specify coverage configuration bus name")
    if _v is None:
        parts.append("Specify coverage configuration bus name = BusCovConf")
    elif _same(_v, "BusCovConf"):
        parts.append("Specify coverage configuration bus name = BusCovConf")
    elif _same(_v, "valid bus name"):
        parts.append("Specify coverage configuration bus name = valid bus name")
    else:
        parts.append("Specify coverage configuration bus name = " + _one(_v))
    # Source of sensor configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Source of sensor configuration bus name")
    if _v is None:
        parts.append("Source of name for sensor configuration bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for sensor configuration bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for sensor configuration bus = Property")
    else:
        parts.append("Source of name for sensor configuration bus = " + _one(_v))
    # Specify sensor configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Specify sensor configuration bus name")
    if _v is None:
        parts.append("Specify sensor configuration bus name = BusSensorConf")
    elif _same(_v, "BusSensorConf"):
        parts.append("Specify sensor configuration bus name = BusSensorConf")
    elif _same(_v, "valid bus name"):
        parts.append("Specify sensor configuration bus name = valid bus name")
    else:
        parts.append("Specify sensor configuration bus name = " + _one(_v))
    # Source of emitter configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Source of emitter configuration bus name")
    if _v is None:
        parts.append("Source of name for emitter configuration bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for emitter configuration bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for emitter configuration bus = Property")
    else:
        parts.append("Source of name for emitter configuration bus = " + _one(_v))
    # Specify emitter configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Specify emitter configuration bus name")
    if _v is None:
        parts.append("Specify emitter configuration bus name = BusEmitterConf")
    elif _same(_v, "BusEmitterConf"):
        parts.append("Specify emitter configuration bus name = BusEmitterConf")
    elif _same(_v, "valid bus name"):
        parts.append("Specify emitter configuration bus name = valid bus name")
    else:
        parts.append("Specify emitter configuration bus name = " + _one(_v))
    # Source of maximum number of sensors：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of sensors")
    if _v is None:
        parts.append("Source of maximum number of sensors = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of maximum number of sensors = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of sensors = Property")
    else:
        parts.append("Source of maximum number of sensors = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("Maximum number of sensors = 10")
    else:
        parts.append("Maximum number of sensors = " + _one(_v))
    # Source of maximum number of emitters：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of emitters")
    if _v is None:
        parts.append("Source of maximum number of emitters = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of maximum number of emitters = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of emitters = Property")
    else:
        parts.append("Source of maximum number of emitters = " + _one(_v))
    # Maximum number of emitters：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of emitters")
    if _v in (None, ''):
        parts.append("Maximum number of emitters = 10")
    else:
        parts.append("Maximum number of emitters = " + _one(_v))

