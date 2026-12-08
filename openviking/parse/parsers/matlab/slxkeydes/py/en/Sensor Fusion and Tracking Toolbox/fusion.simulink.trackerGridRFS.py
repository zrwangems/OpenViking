# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Grid_Based_Multi_Object_Tracker.md
"""块描述：fusion.simulink.trackerGridRFS（Sensor Fusion and Tracking Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackerGridRFS"
TITLE = "Grid-Based Multi Object Tracker"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Grid_Based_Multi_Object_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Grid-based multi-object tracker using random finite set approach"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Grid-Based Multi Object Tracker is a tracker capable of processing detections of multiple targets from multiple sensors in a 2-D environment."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Sensor Data", "input", "Sensor data Simulink ® bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "Track update time real scalar"),
    ("Sensor Configurations", "input", "Configurations of tracking sensors Simulink bus containing MATLAB structure"),
    ("State Parameters", "input", "Track state parameters Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "Confirmed tracks Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "Tentative tracks Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "Confirmed and Tentative tracks Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tracker identifier", "Tracker identifier", "Unique tracker identifier", "value", "0"),
    ("Maximum number of tracks", "Maximum number of tracks", "Maximum number of tracks", "value", "100"),
    ("Maximum number of sensors", "Maximum number of sensors", "Maximum number of sensors", "value", "20"),
    ("Sensor configurations", "Sensor configurations", "Configurations of tracking sensors", "value", "struct('SensorIndex',1,'IsValidTime',true,'SensorLimits',[-180 180; 0 100])"),
    ("Update sensor configurations with time", "Update sensor configurations with time", "Update sensor configurations with time", "toggle", "off"),
    ("Track state parameters", "Track state parameters", "Parameters of track state reference frame structure", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "Update track state parameters with time", "toggle", "off"),
    ("Enable GPU computation", "Enable GPU computation", "Enable GPU computation", "toggle", "off"),
    ("X-dimension of grid", "X-dimension of grid", "X-dimension of grid", "value", "100"),
    ("Y-dimension of grid", "Y-dimension of grid", "Y-dimension of grid", "value", "100"),
    ("Resolution of grid", "Resolution of grid", "Resolution of grid", "value", "1"),
    ("Grid origin", "Grid origin", "Origin of grid", "value", "[-50 -50]"),
    ("Simulate using", "Simulate using", "Type of simulation to run Interpreted", "choice", "Execution"),
    ("Motion model for tracking", "Motion model for tracking", "Motion model for tracking", "choice", "constant-velocity"),
    ("Minimum and maximum velocity of objects (m/s)", "Minimum and maximum velocity of objects (m/s)", "Minimum and maximum velocities of objects", "value", "(m/s) [-10 10; -10 10]"),
    ("Enable additive process noise", "Enable additive process noise", "Enable additive process noise", "choice", "false"),
    ("Process noise covariance matrix", "Process noise covariance matrix", "Process noise covariance matrix", "value", "eye(2)"),
    ("Number of persistent particles", "Number of persistent particles", "Number of persistent particles", "value", "1e5"),
    ("Number of new-born particles per step", "Number of new-born particles per step", "Number of new-born particles per step", "value", "1e4"),
    ("Probability of birth in a cell per step", "Probability of birth in a cell per step", "Probability of birth in a cell per step", "value", "0.01"),
    ("Death rate of targets per unit time", "Death rate of targets per unit time", "Death rate of targets per unit time", "value", "1e-3"),
    ("Confidence in free space prediction", "Confidence in free space prediction", "Confidence in free space prediction", "value", "0.8"),
    ("Random number generation", "Random number generation", "Method of random number seed generation", "choice", "Repeatable"),
    ("Initial Seed", "Initial Seed", "Initial seed for randomization", "value", "0"),
    ("Clustering method for new object extraction", "Clustering method for new object extraction", "Clustering method for new object extraction", "choice", "DBSCAN"),
    ("Threshold for DBSCAN clustering", "Threshold for DBSCAN clustering", "Threshold for", "value", "DBSCAN clustering 5"),
    ("Minimum number of cells per cluster for DBSCAN", "Minimum number of cells per cluster for DBSCAN", "Minimum number of cells per cluster for", "value", "DBSCAN 2"),
    ("Name of 'Custom' clustering function", "Name of 'Custom' clustering function", "Name of custom clustering function function name", "value", None),
    ("Function to initialize tracks from grid cell sets", "Function to initialize tracks from grid cell sets", "Function to initialize tracks from grid cell sets", "choice", "trackerGridRFS.defaultTrackInitialization"),
    ("Function to update existing tracks", "Function to update existing tracks", "Function to update existing tracks", "choice", "trackerGridRFS.defaultTrackUpdate"),
    ("Threshold for assigning dynamic grid cells to tracks", "Threshold for assigning dynamic grid cells to tracks", "Threshold for assigning dynamic grid cells to tracks", "value", "30"),
    ("Confirmation threshold [M N]", "Confirmation threshold [M N]", "Threshold for track confirmation", "value", "[2 3]"),
    ("Deletion threshold [P Q]", "Deletion threshold [P Q]", "Threshold for track deletion", "value", "[5 5]"),
    ("Enable dynamic grid map visualization", "Enable dynamic grid map visualization", "Enable dynamic grid map visualization", "toggle", "on"),
    ("Plot velocity", "Plot velocity", "Enable velocity plotting", "toggle", "off"),
    ("Fast update", "Fast update", "Enable updating from previous map", "toggle", "on"),
    ("Invert colors", "Invert colors", "Enable inverted colors", "toggle", "off"),
    ("Prediction time source", "Prediction time source", "Source of prediction time", "choice", "Input port"),
    ("Enable tentative tracks output", "Enable tentative tracks output", "Enable output port for tentative tracks", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "Enable output port for all tracks", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "Source of output track bus name", "choice", "Auto"),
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
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("Maximum number of tracks = 100")
    else:
        parts.append("Maximum number of tracks = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("Maximum number of sensors = 20")
    else:
        parts.append("Maximum number of sensors = " + _one(_v))
    # Sensor configurations：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor configurations")
    if _v in (None, ''):
        parts.append("Configurations of tracking sensors = struct('SensorIndex',1,'IsValidTime',true,'SensorLimits',[-180 180; 0 100])")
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
        parts.append("Parameters of track state reference frame structure = " + _one(_v))
    # Update track state parameters with time：开关量，if/else 分支
    _v = _get(values, "Update track state parameters with time")
    if _v is None:
        parts.append("Update track state parameters with time = off")
    elif _on(_v):
        parts.append("Update track state parameters with time = on")
    else:
        parts.append("Update track state parameters with time = off")
    # Enable GPU computation：开关量，if/else 分支
    _v = _get(values, "Enable GPU computation")
    if _v is None:
        parts.append("Enable GPU computation = off")
    elif _on(_v):
        parts.append("Enable GPU computation = on")
    else:
        parts.append("Enable GPU computation = off")
    # X-dimension of grid：要填值或数据，取实例值或占位符
    _v = _get(values, "X-dimension of grid")
    if _v in (None, ''):
        parts.append("X-dimension of grid = 100")
    else:
        parts.append("X-dimension of grid = " + _one(_v))
    # Y-dimension of grid：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-dimension of grid")
    if _v in (None, ''):
        parts.append("Y-dimension of grid = 100")
    else:
        parts.append("Y-dimension of grid = " + _one(_v))
    # Resolution of grid：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution of grid")
    if _v in (None, ''):
        parts.append("Resolution of grid = 1")
    else:
        parts.append("Resolution of grid = " + _one(_v))
    # Grid origin：要填值或数据，取实例值或占位符
    _v = _get(values, "Grid origin")
    if _v in (None, ''):
        parts.append("Origin of grid = [-50 -50]")
    else:
        parts.append("Origin of grid = " + _one(_v))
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
    # Motion model for tracking：选择量，按文档取值分支
    _v = _get(values, "Motion model for tracking")
    if _v is None:
        parts.append("Motion model for tracking = constant-velocity")
    elif _same(_v, "constant-velocity"):
        parts.append("Motion model for tracking = constant-velocity")
    elif _same(_v, "constant-acceleration"):
        parts.append("Motion model for tracking = constant-acceleration")
    elif _same(_v, "constant-turnrate"):
        parts.append("Motion model for tracking = constant-turnrate")
    else:
        parts.append("Motion model for tracking = " + _one(_v))
    # Minimum and maximum velocity of objects (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum and maximum velocity of objects (m/s)")
    if _v in (None, ''):
        parts.append("Minimum and maximum velocities of objects = (m/s) [-10 10; -10 10]")
    else:
        parts.append("Minimum and maximum velocities of objects = " + _one(_v))
    # Enable additive process noise：选择量，按文档取值分支
    _v = _get(values, "Enable additive process noise")
    if _v is None:
        parts.append("Enable additive process noise = false")
    elif _same(_v, "false"):
        parts.append("Enable additive process noise = false")
    elif _same(_v, "true"):
        parts.append("Enable additive process noise = true")
    else:
        parts.append("Enable additive process noise = " + _one(_v))
    # Process noise covariance matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Process noise covariance matrix")
    if _v in (None, ''):
        parts.append("Process noise covariance matrix = eye(2)")
    else:
        parts.append("Process noise covariance matrix = " + _one(_v))
    # Number of persistent particles：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of persistent particles")
    if _v in (None, ''):
        parts.append("Number of persistent particles = 1e5")
    else:
        parts.append("Number of persistent particles = " + _one(_v))
    # Number of new-born particles per step：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of new-born particles per step")
    if _v in (None, ''):
        parts.append("Number of new-born particles per step = 1e4")
    else:
        parts.append("Number of new-born particles per step = " + _one(_v))
    # Probability of birth in a cell per step：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of birth in a cell per step")
    if _v in (None, ''):
        parts.append("Probability of birth in a cell per step = 0.01")
    else:
        parts.append("Probability of birth in a cell per step = " + _one(_v))
    # Death rate of targets per unit time：要填值或数据，取实例值或占位符
    _v = _get(values, "Death rate of targets per unit time")
    if _v in (None, ''):
        parts.append("Death rate of targets per unit time = 1e-3")
    else:
        parts.append("Death rate of targets per unit time = " + _one(_v))
    # Confidence in free space prediction：要填值或数据，取实例值或占位符
    _v = _get(values, "Confidence in free space prediction")
    if _v in (None, ''):
        parts.append("Confidence in free space prediction = 0.8")
    else:
        parts.append("Confidence in free space prediction = " + _one(_v))
    # Random number generation：选择量，按文档取值分支
    _v = _get(values, "Random number generation")
    if _v is None:
        parts.append("Method of random number seed generation = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("Method of random number seed generation = Repeatable")
    elif _same(_v, "Not repeatable"):
        parts.append("Method of random number seed generation = Not repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("Method of random number seed generation = Specify seed")
    else:
        parts.append("Method of random number seed generation = " + _one(_v))
    # Initial Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Seed")
    if _v in (None, ''):
        parts.append("Initial seed for randomization = 0")
    else:
        parts.append("Initial seed for randomization = " + _one(_v))
    # Clustering method for new object extraction：选择量，按文档取值分支
    _v = _get(values, "Clustering method for new object extraction")
    if _v is None:
        parts.append("Clustering method for new object extraction = DBSCAN")
    elif _same(_v, "DBSCAN"):
        parts.append("Clustering method for new object extraction = DBSCAN")
    elif _same(_v, "Custom"):
        parts.append("Clustering method for new object extraction = Custom")
    else:
        parts.append("Clustering method for new object extraction = " + _one(_v))
    # Threshold for DBSCAN clustering：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for DBSCAN clustering")
    if _v in (None, ''):
        parts.append("Threshold for = DBSCAN clustering 5")
    else:
        parts.append("Threshold for = " + _one(_v))
    # Minimum number of cells per cluster for DBSCAN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum number of cells per cluster for DBSCAN")
    if _v in (None, ''):
        parts.append("Minimum number of cells per cluster for = DBSCAN 2")
    else:
        parts.append("Minimum number of cells per cluster for = " + _one(_v))
    # Name of 'Custom' clustering function：要填值或数据，取实例值或占位符
    _v = _get(values, "Name of 'Custom' clustering function")
    if _v not in (None, ''):
        parts.append("Name of custom clustering function function name = " + _one(_v))
    # Function to initialize tracks from grid cell sets：选择量，按文档取值分支
    _v = _get(values, "Function to initialize tracks from grid cell sets")
    if _v is None:
        parts.append("Function to initialize tracks from grid cell sets = trackerGridRFS.defaultTrackInitialization")
    elif _same(_v, "trackerGridRFS.defaultTrackInitialization"):
        parts.append("Function to initialize tracks from grid cell sets = trackerGridRFS.defaultTrackInitialization")
    elif _same(_v, "function name"):
        parts.append("Function to initialize tracks from grid cell sets = function name")
    else:
        parts.append("Function to initialize tracks from grid cell sets = " + _one(_v))
    # Function to update existing tracks：选择量，按文档取值分支
    _v = _get(values, "Function to update existing tracks")
    if _v is None:
        parts.append("Function to update existing tracks = trackerGridRFS.defaultTrackUpdate")
    elif _same(_v, "trackerGridRFS.defaultTrackUpdate"):
        parts.append("Function to update existing tracks = trackerGridRFS.defaultTrackUpdate")
    elif _same(_v, "function name"):
        parts.append("Function to update existing tracks = function name")
    else:
        parts.append("Function to update existing tracks = " + _one(_v))
    # Threshold for assigning dynamic grid cells to tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for assigning dynamic grid cells to tracks")
    if _v in (None, ''):
        parts.append("Threshold for assigning dynamic grid cells to tracks = 30")
    else:
        parts.append("Threshold for assigning dynamic grid cells to tracks = " + _one(_v))
    # Confirmation threshold [M N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Confirmation threshold [M N]")
    if _v in (None, ''):
        parts.append("Threshold for track confirmation = [2 3]")
    else:
        parts.append("Threshold for track confirmation = " + _one(_v))
    # Deletion threshold [P Q]：要填值或数据，取实例值或占位符
    _v = _get(values, "Deletion threshold [P Q]")
    if _v in (None, ''):
        parts.append("Threshold for track deletion = [5 5]")
    else:
        parts.append("Threshold for track deletion = " + _one(_v))
    # Enable dynamic grid map visualization：开关量，if/else 分支
    _v = _get(values, "Enable dynamic grid map visualization")
    if _v is None:
        parts.append("Enable dynamic grid map visualization = on")
    elif _on(_v):
        parts.append("Enable dynamic grid map visualization = on")
    else:
        parts.append("Enable dynamic grid map visualization = off")
    # Plot velocity：开关量，if/else 分支
    _v = _get(values, "Plot velocity")
    if _v is None:
        parts.append("Enable velocity plotting = off")
    elif _on(_v):
        parts.append("Enable velocity plotting = on")
    else:
        parts.append("Enable velocity plotting = off")
    # Fast update：开关量，if/else 分支
    _v = _get(values, "Fast update")
    if _v is None:
        parts.append("Enable updating from previous map = on")
    elif _on(_v):
        parts.append("Enable updating from previous map = on")
    else:
        parts.append("Enable updating from previous map = off")
    # Invert colors：开关量，if/else 分支
    _v = _get(values, "Invert colors")
    if _v is None:
        parts.append("Enable inverted colors = off")
    elif _on(_v):
        parts.append("Enable inverted colors = on")
    else:
        parts.append("Enable inverted colors = off")
    # Prediction time source：选择量，按文档取值分支
    _v = _get(values, "Prediction time source")
    if _v is None:
        parts.append("Source of prediction time = Input port")
    elif _same(_v, "Input port"):
        parts.append("Source of prediction time = Input port")
    elif _same(_v, "Auto"):
        parts.append("Source of prediction time = Auto")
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

