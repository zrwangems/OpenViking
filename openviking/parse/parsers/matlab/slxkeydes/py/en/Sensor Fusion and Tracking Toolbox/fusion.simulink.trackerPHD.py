# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Probability_Hypothesis_Density_Tracker.md
"""块描述：fusion.simulink.trackerPHD（Sensor Fusion and Tracking Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackerPHD"
TITLE = "Probability Hypothesis Density Tracker"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Probability_Hypothesis_Density_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Multi-sensor, multi-object PHD tracker"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Probability Hypothesis Density (PHD) Tracker block creates and manages tracks of stationary and moving objects in a multi-sensor environment."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "input", "Detection list Simulink ® bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "Track update time real scalar"),
    ("Sensor Configurations", "input", "Configurations of tracking sensors Simulink bus containing MATLAB structure"),
    ("State Parameters", "input", "Track state parameters Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "Confirmed tracks Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "Tentative tracks Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "Confirmed and Tentative tracks Simulink bus containing MATLAB structure"),
    ("Info", "output", "Additional information for analyzing track updates Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tracker identifier", "Tracker identifier", "Unique tracker identifier", "value", "0"),
    ("Detection partition function", "Detection partition function", "Function to partition detections into detection cells", "choice", "partitionDetections"),
    ("Assignment threshold", "Assignment threshold", "Threshold of selecting detections for component initialization", "value", "25"),
    ("Maximum number of sensors", "Maximum number of sensors", "Maximum number of sensors", "value", "20"),
    ("Maximum number of tracks", "Maximum number of tracks", "Maximum number of tracks", "value", "1000"),
    ("Maximum number of components", "Maximum number of components", "Maximum number of components", "value", "1000"),
    ("Sensor configurations", "Sensor configurations", "Configurations of tracking sensors", "value", "struct('SensorIndex',1,'IsValidTime',true)"),
    ("Update sensor configurations with time", "Update sensor configurations with time", "Update sensor configurations with time", "toggle", "off"),
    ("Track state parameters", "Track state parameters", "Parameters of track state reference frame", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "Update track state parameters with time", "toggle", "off"),
    ("Simulate using", "Simulate using", "Type of simulation to run Interpreted", "choice", "Execution"),
    ("Birth rate of new targets", "Birth rate of new targets", "Birth rate of new targets in the density", "value", "1e-3"),
    ("Death rate of components", "Death rate of components", "Death rate of components in the density", "value", "1e-6"),
    ("Threshold for initializing tentative tracks", "Threshold for initializing tentative tracks", "Threshold for initializing tentative track", "value", "0.5"),
    ("Threshold for track confirmation", "Threshold for track confirmation", "Threshold for track confirmation", "value", "0.8"),
    ("Threshold for track deletion", "Threshold for track deletion", "Threshold for component deletion", "value", "1e-3"),
    ("Threshold for components merging", "Threshold for components merging", "Threshold for components merging", "value", "25"),
    ("Thresholds for label management", "Thresholds for label management", "Thresholds for label management", "value", "[1.1 1 0.8]"),
    ("Prediction time source", "Prediction time source", "Source of prediction time", "choice", "Auto"),
    ("Enable tentative tracks output", "Enable tentative tracks output", "Enable output port for tentative tracks", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "Enable output port for all tracks", "toggle", "off"),
    ("Enable information output", "Enable information output", "Enable output port for analysis information", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "Source of output track bus name", "choice", "Auto"),
    ("Source of output info bus name", "Source of output info bus name", "Source of output information bus name", "choice", "Auto"),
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
    # Tracker identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Tracker identifier")
    if _v in (None, ''):
        parts.append("Unique tracker identifier = 0")
    else:
        parts.append("Unique tracker identifier = " + _one(_v))
    # Detection partition function：选择量，按文档取值分支
    _v = _get(values, "Detection partition function")
    if _v is None:
        parts.append("Function to partition detections into detection cells = partitionDetections")
    elif _same(_v, "partitionDetections"):
        parts.append("Function to partition detections into detection cells = partitionDetections")
    elif _same(_v, "function name"):
        parts.append("Function to partition detections into detection cells = function name")
    else:
        parts.append("Function to partition detections into detection cells = " + _one(_v))
    # Assignment threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Assignment threshold")
    if _v in (None, ''):
        parts.append("Threshold of selecting detections for component initialization = 25")
    else:
        parts.append("Threshold of selecting detections for component initialization = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("Maximum number of sensors = 20")
    else:
        parts.append("Maximum number of sensors = " + _one(_v))
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("Maximum number of tracks = 1000")
    else:
        parts.append("Maximum number of tracks = " + _one(_v))
    # Maximum number of components：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of components")
    if _v in (None, ''):
        parts.append("Maximum number of components = 1000")
    else:
        parts.append("Maximum number of components = " + _one(_v))
    # Sensor configurations：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor configurations")
    if _v in (None, ''):
        parts.append("Configurations of tracking sensors = struct('SensorIndex',1,'IsValidTime',true)")
    else:
        parts.append("Configurations of tracking sensors = " + _one(_v))
    # Update sensor configurations with time：开关量，if/else 分支
    _v = _get(values, "Update sensor configurations with time")
    if _v is None:
        parts.append("Update sensor configurations with time = off")
    elif _on(_v):
        parts.append("Update sensor configurations with time = on")
    else:
        parts.append("Update sensor configurations with time = off")
    # Track state parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Track state parameters")
    if _v not in (None, ''):
        parts.append("Parameters of track state reference frame = " + _one(_v))
    # Update track state parameters with time：开关量，if/else 分支
    _v = _get(values, "Update track state parameters with time")
    if _v is None:
        parts.append("Update track state parameters with time = off")
    elif _on(_v):
        parts.append("Update track state parameters with time = on")
    else:
        parts.append("Update track state parameters with time = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Type of simulation to run Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Type of simulation to run Interpreted = Code Generation")
    else:
        parts.append("Type of simulation to run Interpreted = " + _one(_v))
    # Birth rate of new targets：要填值或数据，取实例值或占位符
    _v = _get(values, "Birth rate of new targets")
    if _v in (None, ''):
        parts.append("Birth rate of new targets in the density = 1e-3")
    else:
        parts.append("Birth rate of new targets in the density = " + _one(_v))
    # Death rate of components：要填值或数据，取实例值或占位符
    _v = _get(values, "Death rate of components")
    if _v in (None, ''):
        parts.append("Death rate of components in the density = 1e-6")
    else:
        parts.append("Death rate of components in the density = " + _one(_v))
    # Threshold for initializing tentative tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for initializing tentative tracks")
    if _v in (None, ''):
        parts.append("Threshold for initializing tentative track = 0.5")
    else:
        parts.append("Threshold for initializing tentative track = " + _one(_v))
    # Threshold for track confirmation：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for track confirmation")
    if _v in (None, ''):
        parts.append("Threshold for track confirmation = 0.8")
    else:
        parts.append("Threshold for track confirmation = " + _one(_v))
    # Threshold for track deletion：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for track deletion")
    if _v in (None, ''):
        parts.append("Threshold for component deletion = 1e-3")
    else:
        parts.append("Threshold for component deletion = " + _one(_v))
    # Threshold for components merging：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for components merging")
    if _v in (None, ''):
        parts.append("Threshold for components merging = 25")
    else:
        parts.append("Threshold for components merging = " + _one(_v))
    # Thresholds for label management：要填值或数据，取实例值或占位符
    _v = _get(values, "Thresholds for label management")
    if _v in (None, ''):
        parts.append("Thresholds for label management = [1.1 1 0.8]")
    else:
        parts.append("Thresholds for label management = " + _one(_v))
    # Prediction time source：选择量，按文档取值分支
    _v = _get(values, "Prediction time source")
    if _v is None:
        parts.append("Source of prediction time = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of prediction time = Auto")
    elif _same(_v, "Input port"):
        parts.append("Source of prediction time = Input port")
    else:
        parts.append("Source of prediction time = " + _one(_v))
    # Enable tentative tracks output：开关量，if/else 分支
    _v = _get(values, "Enable tentative tracks output")
    if _v is None:
        parts.append("Enable output port for tentative tracks = off")
    elif _on(_v):
        parts.append("Enable output port for tentative tracks = on")
    else:
        parts.append("Enable output port for tentative tracks = off")
    # Enable all tracks output：开关量，if/else 分支
    _v = _get(values, "Enable all tracks output")
    if _v is None:
        parts.append("Enable output port for all tracks = off")
    elif _on(_v):
        parts.append("Enable output port for all tracks = on")
    else:
        parts.append("Enable output port for all tracks = off")
    # Enable information output：开关量，if/else 分支
    _v = _get(values, "Enable information output")
    if _v is None:
        parts.append("Enable output port for analysis information = off")
    elif _on(_v):
        parts.append("Enable output port for analysis information = on")
    else:
        parts.append("Enable output port for analysis information = off")
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("Source of output track bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output track bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output track bus name = Property")
    else:
        parts.append("Source of output track bus name = " + _one(_v))
    # Source of output info bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output info bus name")
    if _v is None:
        parts.append("Source of output information bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output information bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output information bus name = Property")
    else:
        parts.append("Source of output information bus name = " + _one(_v))

