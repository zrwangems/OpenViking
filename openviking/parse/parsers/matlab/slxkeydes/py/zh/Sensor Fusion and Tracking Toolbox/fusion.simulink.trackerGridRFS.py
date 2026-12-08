# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Grid_Based_Multi_Object_Tracker.md
"""块描述：fusion.simulink.trackerGridRFS（Sensor Fusion and Tracking Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackerGridRFS"
TITLE = "Grid-Based Multi Object Tracker"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Grid_Based_Multi_Object_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用随机有限集方法的基于网格的多目标跟踪器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Grid-Based Multi Object Tracker 是一种跟踪器，能够在 2-D 环境中处理来自多个传感器的多个目标的检测。该跟踪器使用高分辨率传感器数据（例如点云和雷达检测）跟踪自主系统周围的动态对象。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Sensor Data", "input", "传感器数据 Simulink ® bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "航迹更新时间 real scalar"),
    ("Sensor Configurations", "input", "跟踪传感器的配置 Simulink bus containing MATLAB structure"),
    ("State Parameters", "input", "航迹状态参数 Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "已确认航迹 Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "暂定航迹 Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "确认航迹和暂定航迹 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tracker identifier", "Tracker identifier", "唯一跟踪器标识符", "value", "0"),
    ("Maximum number of tracks", "Maximum number of tracks", "最大航迹数", "value", "100"),
    ("Maximum number of sensors", "Maximum number of sensors", "最大传感器数", "value", "20"),
    ("Sensor configurations", "Sensor configurations", "跟踪传感器的配置", "value", "struct('SensorIndex',1,'IsValidTime',true,'SensorLimits',[-180 180; 0 100])"),
    ("Update sensor configurations with time", "Update sensor configurations with time", "随时间更新传感器配置", "toggle", "off"),
    ("Track state parameters", "Track state parameters", "航迹状态参考系的参数 structure", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "随时间更新航迹状态参数", "toggle", "off"),
    ("Enable GPU computation", "Enable GPU computation", "启用 GPU 计算", "toggle", "off"),
    ("X-dimension of grid", "X-dimension of grid", "网格的", "value", "100"),
    ("Y-dimension of grid", "Y-dimension of grid", "网格的", "value", "100"),
    ("Resolution of grid", "Resolution of grid", "网格分辨率", "value", "1"),
    ("Grid origin", "Grid origin", "网格原点", "value", "[-50 -50]"),
    ("Simulate using", "Simulate using", "要运行的仿真类型 Interpreted", "choice", "Execution"),
    ("Motion model for tracking", "Motion model for tracking", "跟踪运动模型", "choice", "constant-velocity"),
    ("Minimum and maximum velocity of objects (m/s)", "Minimum and maximum velocity of objects (m/s)", "目标的最小和最大速度", "value", "(m/s) [-10 10; -10 10]"),
    ("Enable additive process noise", "Enable additive process noise", "启用加性过程噪声", "choice", "false"),
    ("Process noise covariance matrix", "Process noise covariance matrix", "过程噪声协方差矩阵", "value", "eye(2)"),
    ("Number of persistent particles", "Number of persistent particles", "持续粒子数", "value", "1e5"),
    ("Number of new-born particles per step", "Number of new-born particles per step", "每步新生粒子数", "value", "1e4"),
    ("Probability of birth in a cell per step", "Probability of birth in a cell per step", "每步单元出生概率", "value", "0.01"),
    ("Death rate of targets per unit time", "Death rate of targets per unit time", "单位时间内目标的死亡率", "value", "1e-3"),
    ("Confidence in free space prediction", "Confidence in free space prediction", "自由空间预测置信度", "value", "0.8"),
    ("Random number generation", "Random number generation", "随机数种子生成方法", "choice", "Repeatable"),
    ("Initial Seed", "Initial Seed", "用于随机化的初始种子", "value", "0"),
    ("Clustering method for new object extraction", "Clustering method for new object extraction", "新对象提取的聚类方法", "choice", "DBSCAN"),
    ("Threshold for DBSCAN clustering", "Threshold for DBSCAN clustering", "DBSCAN 聚类阈值", "value", "DBSCAN clustering 5"),
    ("Minimum number of cells per cluster for DBSCAN", "Minimum number of cells per cluster for DBSCAN", "DBSCAN 每簇最小单元数", "value", "DBSCAN 2"),
    ("Name of 'Custom' clustering function", "Name of 'Custom' clustering function", "自定义聚类函数名称 function name", "value", None),
    ("Function to initialize tracks from grid cell sets", "Function to initialize tracks from grid cell sets", "从网格单元集初始化航迹的函数", "choice", "trackerGridRFS.defaultTrackInitialization"),
    ("Function to update existing tracks", "Function to update existing tracks", "更新现有航迹的函数", "choice", "trackerGridRFS.defaultTrackUpdate"),
    ("Threshold for assigning dynamic grid cells to tracks", "Threshold for assigning dynamic grid cells to tracks", "将动态栅格单元分配给航迹的阈值", "value", "30"),
    ("Confirmation threshold [M N]", "Confirmation threshold [M N]", "航迹确认阈值", "value", "[2 3]"),
    ("Deletion threshold [P Q]", "Deletion threshold [P Q]", "航迹删除阈值", "value", "[5 5]"),
    ("Enable dynamic grid map visualization", "Enable dynamic grid map visualization", "启用动态栅格地图可视化", "toggle", "on"),
    ("Plot velocity", "Plot velocity", "启用速度绘制", "toggle", "off"),
    ("Fast update", "Fast update", "启用从上一地图更新", "toggle", "on"),
    ("Invert colors", "Invert colors", "启用反色", "toggle", "off"),
    ("Prediction time source", "Prediction time source", "预测时间来源", "choice", "Input port"),
    ("Enable tentative tracks output", "Enable tentative tracks output", "启用暂定航迹输出端口", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "启用所有航迹输出端口", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "输出航迹总线名称的来源", "choice", "Auto"),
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
        parts.append("唯一跟踪器标识符 = 0")
    else:
        parts.append("唯一跟踪器标识符 = " + _one(_v))
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("最大航迹数 = 100")
    else:
        parts.append("最大航迹数 = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("最大传感器数 = 20")
    else:
        parts.append("最大传感器数 = " + _one(_v))
    # Sensor configurations：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor configurations")
    if _v in (None, ''):
        parts.append("跟踪传感器的配置 = struct('SensorIndex',1,'IsValidTime',true,'SensorLimits',[-180 180; 0 100])")
    else:
        parts.append("跟踪传感器的配置 = " + _one(_v))
    # Update sensor configurations with time：开关量，if/else 分支
    _v = _get(values, "Update sensor configurations with time")
    if _v is None:
        parts.append("随时间更新传感器配置 = 关")
    elif _on(_v):
        parts.append("随时间更新传感器配置 = 开")
    else:
        parts.append("随时间更新传感器配置 = 关")
    # Track state parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Track state parameters")
    if _v not in (None, ''):
        parts.append("航迹状态参考系的参数 structure = " + _one(_v))
    # Update track state parameters with time：开关量，if/else 分支
    _v = _get(values, "Update track state parameters with time")
    if _v is None:
        parts.append("随时间更新航迹状态参数 = 关")
    elif _on(_v):
        parts.append("随时间更新航迹状态参数 = 开")
    else:
        parts.append("随时间更新航迹状态参数 = 关")
    # Enable GPU computation：开关量，if/else 分支
    _v = _get(values, "Enable GPU computation")
    if _v is None:
        parts.append("启用 GPU 计算 = 关")
    elif _on(_v):
        parts.append("启用 GPU 计算 = 开")
    else:
        parts.append("启用 GPU 计算 = 关")
    # X-dimension of grid：要填值或数据，取实例值或占位符
    _v = _get(values, "X-dimension of grid")
    if _v in (None, ''):
        parts.append("网格的 = X 维度 100")
    else:
        parts.append("网格的 = " + _one(_v))
    # Y-dimension of grid：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-dimension of grid")
    if _v in (None, ''):
        parts.append("网格的 = Y 维度 100")
    else:
        parts.append("网格的 = " + _one(_v))
    # Resolution of grid：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution of grid")
    if _v in (None, ''):
        parts.append("网格分辨率 = 1")
    else:
        parts.append("网格分辨率 = " + _one(_v))
    # Grid origin：要填值或数据，取实例值或占位符
    _v = _get(values, "Grid origin")
    if _v in (None, ''):
        parts.append("网格原点 = [-50 -50]")
    else:
        parts.append("网格原点 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("要运行的仿真类型 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("要运行的仿真类型 Interpreted = Code Generation")
    else:
        parts.append("要运行的仿真类型 Interpreted = " + _one(_v))
    # Motion model for tracking：选择量，按文档取值分支
    _v = _get(values, "Motion model for tracking")
    if _v is None:
        parts.append("跟踪运动模型 = constant-velocity")
    elif _same(_v, "constant-velocity"):
        parts.append("跟踪运动模型 = constant-velocity")
    elif _same(_v, "constant-acceleration"):
        parts.append("跟踪运动模型 = constant-acceleration")
    elif _same(_v, "constant-turnrate"):
        parts.append("跟踪运动模型 = constant-turnrate")
    else:
        parts.append("跟踪运动模型 = " + _one(_v))
    # Minimum and maximum velocity of objects (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum and maximum velocity of objects (m/s)")
    if _v in (None, ''):
        parts.append("目标的最小和最大速度 = (m/s) [-10 10; -10 10]")
    else:
        parts.append("目标的最小和最大速度 = " + _one(_v))
    # Enable additive process noise：选择量，按文档取值分支
    _v = _get(values, "Enable additive process noise")
    if _v is None:
        parts.append("启用加性过程噪声 = false")
    elif _same(_v, "false"):
        parts.append("启用加性过程噪声 = false")
    elif _same(_v, "true"):
        parts.append("启用加性过程噪声 = true")
    else:
        parts.append("启用加性过程噪声 = " + _one(_v))
    # Process noise covariance matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Process noise covariance matrix")
    if _v in (None, ''):
        parts.append("过程噪声协方差矩阵 = eye(2)")
    else:
        parts.append("过程噪声协方差矩阵 = " + _one(_v))
    # Number of persistent particles：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of persistent particles")
    if _v in (None, ''):
        parts.append("持续粒子数 = 1e5")
    else:
        parts.append("持续粒子数 = " + _one(_v))
    # Number of new-born particles per step：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of new-born particles per step")
    if _v in (None, ''):
        parts.append("每步新生粒子数 = 1e4")
    else:
        parts.append("每步新生粒子数 = " + _one(_v))
    # Probability of birth in a cell per step：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of birth in a cell per step")
    if _v in (None, ''):
        parts.append("每步单元出生概率 = 0.01")
    else:
        parts.append("每步单元出生概率 = " + _one(_v))
    # Death rate of targets per unit time：要填值或数据，取实例值或占位符
    _v = _get(values, "Death rate of targets per unit time")
    if _v in (None, ''):
        parts.append("单位时间内目标的死亡率 = 1e-3")
    else:
        parts.append("单位时间内目标的死亡率 = " + _one(_v))
    # Confidence in free space prediction：要填值或数据，取实例值或占位符
    _v = _get(values, "Confidence in free space prediction")
    if _v in (None, ''):
        parts.append("自由空间预测置信度 = 0.8")
    else:
        parts.append("自由空间预测置信度 = " + _one(_v))
    # Random number generation：选择量，按文档取值分支
    _v = _get(values, "Random number generation")
    if _v is None:
        parts.append("随机数种子生成方法 = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("随机数种子生成方法 = Repeatable")
    elif _same(_v, "Not repeatable"):
        parts.append("随机数种子生成方法 = Not repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("随机数种子生成方法 = Specify seed")
    else:
        parts.append("随机数种子生成方法 = " + _one(_v))
    # Initial Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Seed")
    if _v in (None, ''):
        parts.append("用于随机化的初始种子 = 0")
    else:
        parts.append("用于随机化的初始种子 = " + _one(_v))
    # Clustering method for new object extraction：选择量，按文档取值分支
    _v = _get(values, "Clustering method for new object extraction")
    if _v is None:
        parts.append("新对象提取的聚类方法 = DBSCAN")
    elif _same(_v, "DBSCAN"):
        parts.append("新对象提取的聚类方法 = DBSCAN")
    elif _same(_v, "Custom"):
        parts.append("新对象提取的聚类方法 = Custom")
    else:
        parts.append("新对象提取的聚类方法 = " + _one(_v))
    # Threshold for DBSCAN clustering：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for DBSCAN clustering")
    if _v in (None, ''):
        parts.append("DBSCAN 聚类阈值 = 5")
    else:
        parts.append("DBSCAN 聚类阈值 = " + _one(_v))
    # Minimum number of cells per cluster for DBSCAN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum number of cells per cluster for DBSCAN")
    if _v in (None, ''):
        parts.append("DBSCAN 每簇最小单元数 = 2")
    else:
        parts.append("DBSCAN 每簇最小单元数 = " + _one(_v))
    # Name of 'Custom' clustering function：要填值或数据，取实例值或占位符
    _v = _get(values, "Name of 'Custom' clustering function")
    if _v not in (None, ''):
        parts.append("自定义聚类函数名称 function name = " + _one(_v))
    # Function to initialize tracks from grid cell sets：选择量，按文档取值分支
    _v = _get(values, "Function to initialize tracks from grid cell sets")
    if _v is None:
        parts.append("从网格单元集初始化航迹的函数 = trackerGridRFS.defaultTrackInitialization")
    elif _same(_v, "trackerGridRFS.defaultTrackInitialization"):
        parts.append("从网格单元集初始化航迹的函数 = trackerGridRFS.defaultTrackInitialization")
    elif _same(_v, "function name"):
        parts.append("从网格单元集初始化航迹的函数 = function name")
    else:
        parts.append("从网格单元集初始化航迹的函数 = " + _one(_v))
    # Function to update existing tracks：选择量，按文档取值分支
    _v = _get(values, "Function to update existing tracks")
    if _v is None:
        parts.append("更新现有航迹的函数 = trackerGridRFS.defaultTrackUpdate")
    elif _same(_v, "trackerGridRFS.defaultTrackUpdate"):
        parts.append("更新现有航迹的函数 = trackerGridRFS.defaultTrackUpdate")
    elif _same(_v, "function name"):
        parts.append("更新现有航迹的函数 = function name")
    else:
        parts.append("更新现有航迹的函数 = " + _one(_v))
    # Threshold for assigning dynamic grid cells to tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for assigning dynamic grid cells to tracks")
    if _v in (None, ''):
        parts.append("将动态栅格单元分配给航迹的阈值 = 30")
    else:
        parts.append("将动态栅格单元分配给航迹的阈值 = " + _one(_v))
    # Confirmation threshold [M N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Confirmation threshold [M N]")
    if _v in (None, ''):
        parts.append("航迹确认阈值 = [2 3]")
    else:
        parts.append("航迹确认阈值 = " + _one(_v))
    # Deletion threshold [P Q]：要填值或数据，取实例值或占位符
    _v = _get(values, "Deletion threshold [P Q]")
    if _v in (None, ''):
        parts.append("航迹删除阈值 = [5 5]")
    else:
        parts.append("航迹删除阈值 = " + _one(_v))
    # Enable dynamic grid map visualization：开关量，if/else 分支
    _v = _get(values, "Enable dynamic grid map visualization")
    if _v is None:
        parts.append("启用动态栅格地图可视化 = 开")
    elif _on(_v):
        parts.append("启用动态栅格地图可视化 = 开")
    else:
        parts.append("启用动态栅格地图可视化 = 关")
    # Plot velocity：开关量，if/else 分支
    _v = _get(values, "Plot velocity")
    if _v is None:
        parts.append("启用速度绘制 = 关")
    elif _on(_v):
        parts.append("启用速度绘制 = 开")
    else:
        parts.append("启用速度绘制 = 关")
    # Fast update：开关量，if/else 分支
    _v = _get(values, "Fast update")
    if _v is None:
        parts.append("启用从上一地图更新 = 开")
    elif _on(_v):
        parts.append("启用从上一地图更新 = 开")
    else:
        parts.append("启用从上一地图更新 = 关")
    # Invert colors：开关量，if/else 分支
    _v = _get(values, "Invert colors")
    if _v is None:
        parts.append("启用反色 = 关")
    elif _on(_v):
        parts.append("启用反色 = 开")
    else:
        parts.append("启用反色 = 关")
    # Prediction time source：选择量，按文档取值分支
    _v = _get(values, "Prediction time source")
    if _v is None:
        parts.append("预测时间来源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("预测时间来源 = Input port")
    elif _same(_v, "Auto"):
        parts.append("预测时间来源 = Auto")
    else:
        parts.append("预测时间来源 = " + _one(_v))
    # Enable tentative tracks output：开关量，if/else 分支
    _v = _get(values, "Enable tentative tracks output")
    if _v is None:
        parts.append("启用暂定航迹输出端口 = 关")
    elif _on(_v):
        parts.append("启用暂定航迹输出端口 = 开")
    else:
        parts.append("启用暂定航迹输出端口 = 关")
    # Enable all tracks output：开关量，if/else 分支
    _v = _get(values, "Enable all tracks output")
    if _v is None:
        parts.append("启用所有航迹输出端口 = 关")
    elif _on(_v):
        parts.append("启用所有航迹输出端口 = 开")
    else:
        parts.append("启用所有航迹输出端口 = 关")
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("输出航迹总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输出航迹总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输出航迹总线名称的来源 = Property")
    else:
        parts.append("输出航迹总线名称的来源 = " + _one(_v))

