# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Sensor Fusion and Tracking Toolbox/Tracking Scenario and Sensor Models/Tracking_Scenario_Reader.md
"""块描述：fusion.simulink.trackingScenarioReader（Sensor Fusion and Tracking Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackingScenarioReader"
TITLE = "Tracking Scenario Reader"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Tracking Scenario and Sensor Models/Tracking_Scenario_Reader.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "读取跟踪场景并生成仿真数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Tracking Scenario Reader 模块读取 trackingScenario 对象或 Tracking Scenario Designer 会话文件，并输出平台位姿和仿真时间。您可以将该模块配置为可选地输出场景中的检测、点云、发射、传感器和发射器配置以及传感器覆盖范围。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Platform Poses", "input", "平台位姿信息 Simulink ® bus containing MATLAB ® structure"),
    ("Platforms", "output", "场景中平台的信息 Simulink bus containing MATLAB structure"),
    ("Simulation Time", "output", "当前仿真时间 nonnegative scalar"),
    ("Coverage Configurations", "output", "场景中的覆盖配置 Simulink bus containing MATLAB structure"),
    ("Detections", "output", "检测列表 Simulink bus containing MATLAB structure"),
    ("Sensor Configuratons", "output", "场景中的传感器配置 Simulink bus containing MATLAB structure"),
    ("Emissions", "output", "场景中的雷达和声纳发射 Simulink bus containing MATLAB structure"),
    ("Emitter Configurations", "output", "场景中的发射器配置 Simulink bus containing MATLAB structure"),
    ("Point Clouds", "output", "点云 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of scenario", "Source of scenario", "跟踪场景的来源", "choice", "trackingScenario"),
    ("Workspace variable name", "Workspace variable name", "工作区变量名称 trackingScenario variable name", "value", None),
    ("Session file", "Session file", "Session file Tracking Scenario Designer session file name", "value", None),
    ("Source of platform pose", "Source of platform pose", "平台位姿的来源", "choice", "Scenario"),
    ("Sample time (s)", "Sample time (s)", "仿真的采样时间", "value", "0.1"),
    ("Coordinate system to report platform poses", "Coordinate system to report platform poses", "用于报告平台位姿的坐标系", "choice", "Cartesian"),
    ("Include profiles information with platforms", "Include profiles information with platforms", "在平台中包含 profiles 信息", "toggle", "off"),
    ("Detections", "Detections", "启用检测输出端口", "toggle", "off"),
    ("Point clouds", "Point clouds", "启用点云输出端口", "toggle", "off"),
    ("Emissions", "Emissions", "启用发射输出端口", "toggle", "off"),
    ("Enable occlusion in emission propagation", "Enable occlusion in emission propagation", "在发射传播中启用遮挡", "toggle", "on"),
    ("Coverage", "Coverage", "启用覆盖配置输出端口", "toggle", "off"),
    ("Sensor", "Sensor", "启用传感器配置输出端口", "toggle", "off"),
    ("Emitter", "Emitter", "启用发射器配置输出端口", "toggle", "off"),
    ("Random number generation", "Random number generation", "生成随机数种子的方法", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "用于随机化的初始种子", "value", "0"),
    ("Source of platform bus name", "Source of platform bus name", "平台位姿总线名称的来源", "choice", "Auto"),
    ("Specify platform bus name", "Specify platform bus name", "指定平台总线名称", "choice", "BusPlatforms"),
    ("Source of maximum number of platforms", "Source of maximum number of platforms", "最大平台数量的来源", "choice", "Auto"),
    ("Maximum number of platforms", "Maximum number of platforms", "最大平台数量", "value", "50"),
    ("Source of detection bus name", "Source of detection bus name", "检测总线名称的来源", "choice", "Auto"),
    ("Specify detection bus name", "Specify detection bus name", "指定检测总线名称", "choice", "BusDetection"),
    ("Source of maximum number of detections", "Source of maximum number of detections", "最大平台数量的来源", "choice", "Auto"),
    ("Maximum number of detections", "Maximum number of detections", "最大检测数量", "value", "50"),
    ("Source of point cloud bus name", "Source of point cloud bus name", "点云总线名称的来源", "choice", "Auto"),
    ("Specify point cloud bus name", "Specify point cloud bus name", "指定点云总线名称", "choice", "BusPointCloud"),
    ("Maximum number of lidar sensors", "Maximum number of lidar sensors", "最大激光雷达传感器数量", "value", "10"),
    ("Source of maximum number of lidar sensors", "Source of maximum number of lidar sensors", "最大激光雷达传感器数量的来源", "choice", "Auto"),
    ("Source of emission bus name", "Source of emission bus name", "发射总线名称的来源", "choice", "Auto"),
    ("Specify emission bus name", "Specify emission bus name", "指定发射总线名称", "choice", "BusEmission"),
    ("Source of maximum number of emissions", "Source of maximum number of emissions", "最大发射数来源", "choice", "Auto"),
    ("Maximum number of emissions", "Maximum number of emissions", "最大发射数", "value", "50"),
    ("Source of coverage configuration bus name", "Source of coverage configuration bus name", "覆盖配置总线名称来源", "choice", "Auto"),
    ("Specify coverage configuration bus name", "Specify coverage configuration bus name", "指定覆盖配置总线名称", "choice", "BusCovConf"),
    ("Source of sensor configuration bus name", "Source of sensor configuration bus name", "传感器配置总线名称来源", "choice", "Auto"),
    ("Specify sensor configuration bus name", "Specify sensor configuration bus name", "指定传感器配置总线名称", "choice", "BusSensorConf"),
    ("Source of emitter configuration bus name", "Source of emitter configuration bus name", "发射器配置总线名称来源", "choice", "Auto"),
    ("Specify emitter configuration bus name", "Specify emitter configuration bus name", "指定发射器配置总线名称", "choice", "BusEmitterConf"),
    ("Source of maximum number of sensors", "Source of maximum number of sensors", "最大传感器数来源", "choice", "Auto"),
    ("Maximum number of sensors", "Maximum number of sensors", "最大传感器数", "value", "10"),
    ("Source of maximum number of emitters", "Source of maximum number of emitters", "最大发射器数来源", "choice", "Auto"),
    ("Maximum number of emitters", "Maximum number of emitters", "最大发射器数", "value", "10"),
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
        parts.append("跟踪场景的来源 = trackingScenario")
    elif _same(_v, "trackingScenario"):
        parts.append("跟踪场景的来源 = trackingScenario")
    elif _same(_v, "Tracking Scenario Designer session file"):
        parts.append("跟踪场景的来源 = Tracking Scenario Designer session file")
    else:
        parts.append("跟踪场景的来源 = " + _one(_v))
    # Workspace variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Workspace variable name")
    if _v not in (None, ''):
        parts.append("工作区变量名称 trackingScenario variable name = " + _one(_v))
    # Session file：要填值或数据，取实例值或占位符
    _v = _get(values, "Session file")
    if _v not in (None, ''):
        parts.append("Session file Tracking Scenario Designer session file name = " + _one(_v))
    # Source of platform pose：选择量，按文档取值分支
    _v = _get(values, "Source of platform pose")
    if _v is None:
        parts.append("平台位姿的来源 = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("平台位姿的来源 = Scenario")
    elif _same(_v, "Input port"):
        parts.append("平台位姿的来源 = Input port")
    else:
        parts.append("平台位姿的来源 = " + _one(_v))
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("仿真的采样时间 = 0.1")
    else:
        parts.append("仿真的采样时间 = " + _one(_v))
    # Coordinate system to report platform poses：选择量，按文档取值分支
    _v = _get(values, "Coordinate system to report platform poses")
    if _v is None:
        parts.append("用于报告平台位姿的坐标系 = Cartesian")
    elif _same(_v, "Cartesian"):
        parts.append("用于报告平台位姿的坐标系 = Cartesian")
    elif _same(_v, "Geodetic"):
        parts.append("用于报告平台位姿的坐标系 = Geodetic")
    else:
        parts.append("用于报告平台位姿的坐标系 = " + _one(_v))
    # Include profiles information with platforms：开关量，if/else 分支
    _v = _get(values, "Include profiles information with platforms")
    if _v is None:
        parts.append("在平台中包含 profiles 信息 = 关")
    elif _on(_v):
        parts.append("在平台中包含 profiles 信息 = 开")
    else:
        parts.append("在平台中包含 profiles 信息 = 关")
    # Detections：开关量，if/else 分支
    _v = _get(values, "Detections")
    if _v is None:
        parts.append("启用检测输出端口 = 关")
    elif _on(_v):
        parts.append("启用检测输出端口 = 开")
    else:
        parts.append("启用检测输出端口 = 关")
    # Point clouds：开关量，if/else 分支
    _v = _get(values, "Point clouds")
    if _v is None:
        parts.append("启用点云输出端口 = 关")
    elif _on(_v):
        parts.append("启用点云输出端口 = 开")
    else:
        parts.append("启用点云输出端口 = 关")
    # Emissions：开关量，if/else 分支
    _v = _get(values, "Emissions")
    if _v is None:
        parts.append("启用发射输出端口 = 关")
    elif _on(_v):
        parts.append("启用发射输出端口 = 开")
    else:
        parts.append("启用发射输出端口 = 关")
    # Enable occlusion in emission propagation：开关量，if/else 分支
    _v = _get(values, "Enable occlusion in emission propagation")
    if _v is None:
        parts.append("在发射传播中启用遮挡 = 开")
    elif _on(_v):
        parts.append("在发射传播中启用遮挡 = 开")
    else:
        parts.append("在发射传播中启用遮挡 = 关")
    # Coverage：开关量，if/else 分支
    _v = _get(values, "Coverage")
    if _v is None:
        parts.append("启用覆盖配置输出端口 = 关")
    elif _on(_v):
        parts.append("启用覆盖配置输出端口 = 开")
    else:
        parts.append("启用覆盖配置输出端口 = 关")
    # Sensor：开关量，if/else 分支
    _v = _get(values, "Sensor")
    if _v is None:
        parts.append("启用传感器配置输出端口 = 关")
    elif _on(_v):
        parts.append("启用传感器配置输出端口 = 开")
    else:
        parts.append("启用传感器配置输出端口 = 关")
    # Emitter：开关量，if/else 分支
    _v = _get(values, "Emitter")
    if _v is None:
        parts.append("启用发射器配置输出端口 = 关")
    elif _on(_v):
        parts.append("启用发射器配置输出端口 = 开")
    else:
        parts.append("启用发射器配置输出端口 = 关")
    # Random number generation：选择量，按文档取值分支
    _v = _get(values, "Random number generation")
    if _v is None:
        parts.append("生成随机数种子的方法 = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("生成随机数种子的方法 = Repeatable")
    elif _same(_v, "Not repeatable"):
        parts.append("生成随机数种子的方法 = Not repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("生成随机数种子的方法 = Specify seed")
    else:
        parts.append("生成随机数种子的方法 = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("用于随机化的初始种子 = 0")
    else:
        parts.append("用于随机化的初始种子 = " + _one(_v))
    # Source of platform bus name：选择量，按文档取值分支
    _v = _get(values, "Source of platform bus name")
    if _v is None:
        parts.append("平台位姿总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("平台位姿总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("平台位姿总线名称的来源 = Property")
    else:
        parts.append("平台位姿总线名称的来源 = " + _one(_v))
    # Specify platform bus name：选择量，按文档取值分支
    _v = _get(values, "Specify platform bus name")
    if _v is None:
        parts.append("指定平台总线名称 = BusPlatforms")
    elif _same(_v, "BusPlatforms"):
        parts.append("指定平台总线名称 = BusPlatforms")
    elif _same(_v, "valid bus name"):
        parts.append("指定平台总线名称 = valid bus name")
    else:
        parts.append("指定平台总线名称 = " + _one(_v))
    # Source of maximum number of platforms：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of platforms")
    if _v is None:
        parts.append("最大平台数量的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("最大平台数量的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("最大平台数量的来源 = Property")
    else:
        parts.append("最大平台数量的来源 = " + _one(_v))
    # Maximum number of platforms：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of platforms")
    if _v in (None, ''):
        parts.append("最大平台数量 = 50")
    else:
        parts.append("最大平台数量 = " + _one(_v))
    # Source of detection bus name：选择量，按文档取值分支
    _v = _get(values, "Source of detection bus name")
    if _v is None:
        parts.append("检测总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("检测总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("检测总线名称的来源 = Property")
    else:
        parts.append("检测总线名称的来源 = " + _one(_v))
    # Specify detection bus name：选择量，按文档取值分支
    _v = _get(values, "Specify detection bus name")
    if _v is None:
        parts.append("指定检测总线名称 = BusDetection")
    elif _same(_v, "BusDetection"):
        parts.append("指定检测总线名称 = BusDetection")
    elif _same(_v, "valid bus name"):
        parts.append("指定检测总线名称 = valid bus name")
    else:
        parts.append("指定检测总线名称 = " + _one(_v))
    # Source of maximum number of detections：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of detections")
    if _v is None:
        parts.append("最大平台数量的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("最大平台数量的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("最大平台数量的来源 = Property")
    else:
        parts.append("最大平台数量的来源 = " + _one(_v))
    # Maximum number of detections：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of detections")
    if _v in (None, ''):
        parts.append("最大检测数量 = 50")
    else:
        parts.append("最大检测数量 = " + _one(_v))
    # Source of point cloud bus name：选择量，按文档取值分支
    _v = _get(values, "Source of point cloud bus name")
    if _v is None:
        parts.append("点云总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("点云总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("点云总线名称的来源 = Property")
    else:
        parts.append("点云总线名称的来源 = " + _one(_v))
    # Specify point cloud bus name：选择量，按文档取值分支
    _v = _get(values, "Specify point cloud bus name")
    if _v is None:
        parts.append("指定点云总线名称 = BusPointCloud")
    elif _same(_v, "BusPointCloud"):
        parts.append("指定点云总线名称 = BusPointCloud")
    elif _same(_v, "valid bus name"):
        parts.append("指定点云总线名称 = valid bus name")
    else:
        parts.append("指定点云总线名称 = " + _one(_v))
    # Maximum number of lidar sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of lidar sensors")
    if _v in (None, ''):
        parts.append("最大激光雷达传感器数量 = 10")
    else:
        parts.append("最大激光雷达传感器数量 = " + _one(_v))
    # Source of maximum number of lidar sensors：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of lidar sensors")
    if _v is None:
        parts.append("最大激光雷达传感器数量的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("最大激光雷达传感器数量的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("最大激光雷达传感器数量的来源 = Property")
    else:
        parts.append("最大激光雷达传感器数量的来源 = " + _one(_v))
    # Source of emission bus name：选择量，按文档取值分支
    _v = _get(values, "Source of emission bus name")
    if _v is None:
        parts.append("发射总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("发射总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("发射总线名称的来源 = Property")
    else:
        parts.append("发射总线名称的来源 = " + _one(_v))
    # Specify emission bus name：选择量，按文档取值分支
    _v = _get(values, "Specify emission bus name")
    if _v is None:
        parts.append("指定发射总线名称 = BusEmission")
    elif _same(_v, "BusEmission"):
        parts.append("指定发射总线名称 = BusEmission")
    elif _same(_v, "valid bus name"):
        parts.append("指定发射总线名称 = valid bus name")
    else:
        parts.append("指定发射总线名称 = " + _one(_v))
    # Source of maximum number of emissions：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of emissions")
    if _v is None:
        parts.append("最大发射数来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("最大发射数来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("最大发射数来源 = Property")
    else:
        parts.append("最大发射数来源 = " + _one(_v))
    # Maximum number of emissions：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of emissions")
    if _v in (None, ''):
        parts.append("最大发射数 = 50")
    else:
        parts.append("最大发射数 = " + _one(_v))
    # Source of coverage configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Source of coverage configuration bus name")
    if _v is None:
        parts.append("覆盖配置总线名称来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("覆盖配置总线名称来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("覆盖配置总线名称来源 = Property")
    else:
        parts.append("覆盖配置总线名称来源 = " + _one(_v))
    # Specify coverage configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Specify coverage configuration bus name")
    if _v is None:
        parts.append("指定覆盖配置总线名称 = BusCovConf")
    elif _same(_v, "BusCovConf"):
        parts.append("指定覆盖配置总线名称 = BusCovConf")
    elif _same(_v, "valid bus name"):
        parts.append("指定覆盖配置总线名称 = valid bus name")
    else:
        parts.append("指定覆盖配置总线名称 = " + _one(_v))
    # Source of sensor configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Source of sensor configuration bus name")
    if _v is None:
        parts.append("传感器配置总线名称来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("传感器配置总线名称来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("传感器配置总线名称来源 = Property")
    else:
        parts.append("传感器配置总线名称来源 = " + _one(_v))
    # Specify sensor configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Specify sensor configuration bus name")
    if _v is None:
        parts.append("指定传感器配置总线名称 = BusSensorConf")
    elif _same(_v, "BusSensorConf"):
        parts.append("指定传感器配置总线名称 = BusSensorConf")
    elif _same(_v, "valid bus name"):
        parts.append("指定传感器配置总线名称 = valid bus name")
    else:
        parts.append("指定传感器配置总线名称 = " + _one(_v))
    # Source of emitter configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Source of emitter configuration bus name")
    if _v is None:
        parts.append("发射器配置总线名称来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("发射器配置总线名称来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("发射器配置总线名称来源 = Property")
    else:
        parts.append("发射器配置总线名称来源 = " + _one(_v))
    # Specify emitter configuration bus name：选择量，按文档取值分支
    _v = _get(values, "Specify emitter configuration bus name")
    if _v is None:
        parts.append("指定发射器配置总线名称 = BusEmitterConf")
    elif _same(_v, "BusEmitterConf"):
        parts.append("指定发射器配置总线名称 = BusEmitterConf")
    elif _same(_v, "valid bus name"):
        parts.append("指定发射器配置总线名称 = valid bus name")
    else:
        parts.append("指定发射器配置总线名称 = " + _one(_v))
    # Source of maximum number of sensors：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of sensors")
    if _v is None:
        parts.append("最大传感器数来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("最大传感器数来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("最大传感器数来源 = Property")
    else:
        parts.append("最大传感器数来源 = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("最大传感器数 = 10")
    else:
        parts.append("最大传感器数 = " + _one(_v))
    # Source of maximum number of emitters：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of emitters")
    if _v is None:
        parts.append("最大发射器数来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("最大发射器数来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("最大发射器数来源 = Property")
    else:
        parts.append("最大发射器数来源 = " + _one(_v))
    # Maximum number of emitters：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of emitters")
    if _v in (None, ''):
        parts.append("最大发射器数 = 10")
    else:
        parts.append("最大发射器数 = " + _one(_v))

