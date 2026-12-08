# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Radar_Data_Generator.md
"""块描述：Simulation 3D Radar Data Generator（Simulink 3D Animation，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Radar Data Generator"
TITLE = "Simulation 3D Radar Data Generator"
TOOLBOX = "Simulink 3D Animation"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Radar_Data_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成雷达传感器检测和航迹"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "注意 使用 Simulation 3D Radar Data Generator 模块仿真模型需要 Radar Toolbox。 Simulation 3D Radar Data Generator 模块从雷达传感器模型生成目标的检测报告和航迹报告。使用此模块从 3D 仿真环境中的参与者生成传感器数据。此环境使用 Epic Games® 的 Unreal Engine® 渲染。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Clustered detections", "output", "聚类目标检测 Simulink ® bus containing MATLAB ® structure"),
    ("Tracks", "output", "目标航迹 Simulink bus containing MATLAB structure"),
    ("Detections", "output", "未聚类目标检测 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sensor identifier", "Sensor identifier", "唯一传感器标识符", "value", "1"),
    ("Parent name", "Parent name", "父车辆名称 Scene", "choice", "Origin"),
    ("Coordinate system", "Coordinate system", "用于参与者变换的坐标系", "choice", "Default"),
    ("Mounting location", "Mounting location", "传感器安装位置 Origin", "value", None),
    ("Specify offset", "Specify offset", "指定相对于安装位置的偏移", "toggle", "off"),
    ("Relative translation [X, Y, Z]", "Relative translation [X, Y, Z]", "相对于安装位置的平移偏移量", "value", "[0, 0, 0]"),
    ("Relative rotation [Roll, Pitch, Yaw]", "Relative rotation [Roll, Pitch, Yaw]", "相对于安装位置的旋转偏移量", "value", "[0, 0, 0]"),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "启用雷达测量目标仰角", "toggle", "on"),
    ("Enable range rate measurements", "Enable range rate measurements", "启用雷达测量目标距离变化率", "toggle", "on"),
    ("Add measurement noise to observations", "Add measurement noise to observations", "启用向雷达传感器测量值添加噪声", "toggle", "on"),
    ("Enable generation of reports from false observations", "Enable generation of reports from false observations", "启用创建雷达虚警检测", "toggle", "on"),
    ("Maximum number of target reports", "Maximum number of target reports", "检测或航迹的最大数量", "value", "50"),
    ("Format of generated target reports", "Format of generated target reports", "生成的目标报告格式", "choice", "Clustered detections"),
    ("Coordinate frame used to report detections", "Coordinate frame used to report detections", "报告的检测的坐标系", "choice", "Body"),
    ("Azimuthal resolution (deg)", "Azimuthal resolution (deg)", "雷达方位角分辨率", "value", "4"),
    ("Elevation resolution (deg)", "Elevation resolution (deg)", "雷达仰角分辨率", "value", "5"),
    ("Range resolution (m)", "Range resolution (m)", "雷达距离分辨率", "value", "2.5"),
    ("Range rate resolution (m/s)", "Range rate resolution (m/s)", "雷达距离变化率分辨率", "value", "0.5"),
    ("Azimuth bias fraction", "Azimuth bias fraction", "雷达方位角偏差比例", "value", "0.1"),
    ("Elevation bias fraction", "Elevation bias fraction", "雷达仰角偏差比例", "value", "0.1"),
    ("Range bias fraction", "Range bias fraction", "距离偏差比例", "value", "0.05"),
    ("Range rate bias fraction", "Range rate bias fraction", "距离变化率偏差比例", "value", "0.05"),
    ("Total angular field of view [AZ, EL] (deg)", "Total angular field of view [AZ, EL] (deg)", "雷达的角度视场", "value", "[20 5]"),
    ("Range limits [MIN, MAX] (m)", "Range limits [MIN, MAX] (m)", "雷达的最小和最大距离", "value", "[0 150]"),
    ("Range rate limits [MIN, MAX] (m/s)", "Range rate limits [MIN, MAX] (m/s)", "雷达的最小和最大距离变化率", "value", "(m/s) [-100 100]"),
    ("Detection probability", "Detection probability", "检测目标的概率", "value", "0.9"),
    ("False alarm rate", "False alarm rate", "虚警报告率", "value", "1e-06"),
    ("Reference target range (m)", "Reference target range (m)", "给定检测概率下的参考距离", "value", "100"),
    ("Reference target RCS (dBsm)", "Reference target RCS (dBsm)", "给定检测概率下的参考雷达截面积", "value", "0"),
    ("Center frequency (Hz)", "Center frequency (Hz)", "雷达频带的中心频率", "value", "77e9"),
    ("Select method to specify initial seed", "Select method to specify initial seed", "指定随机数生成器种子的方法", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "随机数生成器种子", "value", "0"),
    ("Actor types to oversample", "Actor types to oversample", "用于改进目标检测的 Actor 类型 Simulation 3D", "choice", "Vehicles"),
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
        parts.append("唯一传感器标识符 = 1")
    else:
        parts.append("唯一传感器标识符 = " + _one(_v))
    # Parent name：选择量，按文档取值分支
    _v = _get(values, "Parent name")
    if _v is None:
        parts.append("父车辆名称 Scene = Origin")
    elif _same(_v, "Origin"):
        parts.append("父车辆名称 Scene = Origin")
    elif _same(_v, "vehicle name"):
        parts.append("父车辆名称 Scene = vehicle name")
    else:
        parts.append("父车辆名称 Scene = " + _one(_v))
    # Coordinate system：选择量，按文档取值分支
    _v = _get(values, "Coordinate system")
    if _v is None:
        parts.append("用于参与者变换的坐标系 = Default")
    elif _same(_v, "Default"):
        parts.append("用于参与者变换的坐标系 = Default")
    elif _same(_v, "MATLAB"):
        parts.append("用于参与者变换的坐标系 = MATLAB")
    elif _same(_v, "ISO8855"):
        parts.append("用于参与者变换的坐标系 = ISO8855")
    elif _same(_v, "AERO"):
        parts.append("用于参与者变换的坐标系 = AERO")
    elif _same(_v, "VRML"):
        parts.append("用于参与者变换的坐标系 = VRML")
    elif _same(_v, "SAE"):
        parts.append("用于参与者变换的坐标系 = SAE")
    else:
        parts.append("用于参与者变换的坐标系 = " + _one(_v))
    # Mounting location：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location")
    if _v not in (None, ''):
        parts.append("传感器安装位置 Origin = " + _one(_v))
    # Specify offset：开关量，if/else 分支
    _v = _get(values, "Specify offset")
    if _v is None:
        parts.append("指定相对于安装位置的偏移 = 关")
    elif _on(_v):
        parts.append("指定相对于安装位置的偏移 = 开")
    else:
        parts.append("指定相对于安装位置的偏移 = 关")
    # Relative translation [X, Y, Z]：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative translation [X, Y, Z]")
    if _v in (None, ''):
        parts.append("相对于安装位置的平移偏移量 = [0, 0, 0]")
    else:
        parts.append("相对于安装位置的平移偏移量 = " + _one(_v))
    # Relative rotation [Roll, Pitch, Yaw]：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative rotation [Roll, Pitch, Yaw]")
    if _v in (None, ''):
        parts.append("相对于安装位置的旋转偏移量 = [0, 0, 0]")
    else:
        parts.append("相对于安装位置的旋转偏移量 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("启用雷达测量目标仰角 = 开")
    elif _on(_v):
        parts.append("启用雷达测量目标仰角 = 开")
    else:
        parts.append("启用雷达测量目标仰角 = 关")
    # Enable range rate measurements：开关量，if/else 分支
    _v = _get(values, "Enable range rate measurements")
    if _v is None:
        parts.append("启用雷达测量目标距离变化率 = 开")
    elif _on(_v):
        parts.append("启用雷达测量目标距离变化率 = 开")
    else:
        parts.append("启用雷达测量目标距离变化率 = 关")
    # Add measurement noise to observations：开关量，if/else 分支
    _v = _get(values, "Add measurement noise to observations")
    if _v is None:
        parts.append("启用向雷达传感器测量值添加噪声 = 开")
    elif _on(_v):
        parts.append("启用向雷达传感器测量值添加噪声 = 开")
    else:
        parts.append("启用向雷达传感器测量值添加噪声 = 关")
    # Enable generation of reports from false observations：开关量，if/else 分支
    _v = _get(values, "Enable generation of reports from false observations")
    if _v is None:
        parts.append("启用创建雷达虚警检测 = 开")
    elif _on(_v):
        parts.append("启用创建雷达虚警检测 = 开")
    else:
        parts.append("启用创建雷达虚警检测 = 关")
    # Maximum number of target reports：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of target reports")
    if _v in (None, ''):
        parts.append("检测或航迹的最大数量 = 50")
    else:
        parts.append("检测或航迹的最大数量 = " + _one(_v))
    # Format of generated target reports：选择量，按文档取值分支
    _v = _get(values, "Format of generated target reports")
    if _v is None:
        parts.append("生成的目标报告格式 = Clustered detections")
    elif _same(_v, "Clustered detections"):
        parts.append("生成的目标报告格式 = Clustered detections")
    elif _same(_v, "Tracks"):
        parts.append("生成的目标报告格式 = Tracks")
    elif _same(_v, "Detections"):
        parts.append("生成的目标报告格式 = Detections")
    else:
        parts.append("生成的目标报告格式 = " + _one(_v))
    # Coordinate frame used to report detections：选择量，按文档取值分支
    _v = _get(values, "Coordinate frame used to report detections")
    if _v is None:
        parts.append("报告的检测的坐标系 = Body")
    elif _same(_v, "Body"):
        parts.append("报告的检测的坐标系 = Body")
    elif _same(_v, "Sensor rectangular"):
        parts.append("报告的检测的坐标系 = Sensor rectangular")
    elif _same(_v, "Sensor spherical"):
        parts.append("报告的检测的坐标系 = Sensor spherical")
    else:
        parts.append("报告的检测的坐标系 = " + _one(_v))
    # Azimuthal resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal resolution (deg)")
    if _v in (None, ''):
        parts.append("雷达方位角分辨率 = 4")
    else:
        parts.append("雷达方位角分辨率 = " + _one(_v))
    # Elevation resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution (deg)")
    if _v in (None, ''):
        parts.append("雷达仰角分辨率 = 5")
    else:
        parts.append("雷达仰角分辨率 = " + _one(_v))
    # Range resolution (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range resolution (m)")
    if _v in (None, ''):
        parts.append("雷达距离分辨率 = 2.5")
    else:
        parts.append("雷达距离分辨率 = " + _one(_v))
    # Range rate resolution (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate resolution (m/s)")
    if _v in (None, ''):
        parts.append("雷达距离变化率分辨率 = 0.5")
    else:
        parts.append("雷达距离变化率分辨率 = " + _one(_v))
    # Azimuth bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth bias fraction")
    if _v in (None, ''):
        parts.append("雷达方位角偏差比例 = 0.1")
    else:
        parts.append("雷达方位角偏差比例 = " + _one(_v))
    # Elevation bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation bias fraction")
    if _v in (None, ''):
        parts.append("雷达仰角偏差比例 = 0.1")
    else:
        parts.append("雷达仰角偏差比例 = " + _one(_v))
    # Range bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Range bias fraction")
    if _v in (None, ''):
        parts.append("距离偏差比例 = 0.05")
    else:
        parts.append("距离偏差比例 = " + _one(_v))
    # Range rate bias fraction：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate bias fraction")
    if _v in (None, ''):
        parts.append("距离变化率偏差比例 = 0.05")
    else:
        parts.append("距离变化率偏差比例 = " + _one(_v))
    # Total angular field of view [AZ, EL] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Total angular field of view [AZ, EL] (deg)")
    if _v in (None, ''):
        parts.append("雷达的角度视场 = [20 5]")
    else:
        parts.append("雷达的角度视场 = " + _one(_v))
    # Range limits [MIN, MAX] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range limits [MIN, MAX] (m)")
    if _v in (None, ''):
        parts.append("雷达的最小和最大距离 = [0 150]")
    else:
        parts.append("雷达的最小和最大距离 = " + _one(_v))
    # Range rate limits [MIN, MAX] (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate limits [MIN, MAX] (m/s)")
    if _v in (None, ''):
        parts.append("雷达的最小和最大距离变化率 = (m/s) [-100 100]")
    else:
        parts.append("雷达的最小和最大距离变化率 = " + _one(_v))
    # Detection probability：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability")
    if _v in (None, ''):
        parts.append("检测目标的概率 = 0.9")
    else:
        parts.append("检测目标的概率 = " + _one(_v))
    # False alarm rate：要填值或数据，取实例值或占位符
    _v = _get(values, "False alarm rate")
    if _v in (None, ''):
        parts.append("虚警报告率 = 1e-06")
    else:
        parts.append("虚警报告率 = " + _one(_v))
    # Reference target range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference target range (m)")
    if _v in (None, ''):
        parts.append("给定检测概率下的参考距离 = 100")
    else:
        parts.append("给定检测概率下的参考距离 = " + _one(_v))
    # Reference target RCS (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference target RCS (dBsm)")
    if _v in (None, ''):
        parts.append("给定检测概率下的参考雷达截面积 = 0")
    else:
        parts.append("给定检测概率下的参考雷达截面积 = " + _one(_v))
    # Center frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency (Hz)")
    if _v in (None, ''):
        parts.append("雷达频带的中心频率 = 77e9")
    else:
        parts.append("雷达频带的中心频率 = " + _one(_v))
    # Select method to specify initial seed：选择量，按文档取值分支
    _v = _get(values, "Select method to specify initial seed")
    if _v is None:
        parts.append("指定随机数生成器种子的方法 = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("指定随机数生成器种子的方法 = Repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("指定随机数生成器种子的方法 = Specify seed")
    elif _same(_v, "Not repeatable"):
        parts.append("指定随机数生成器种子的方法 = Not repeatable")
    else:
        parts.append("指定随机数生成器种子的方法 = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("随机数生成器种子 = 0")
    else:
        parts.append("随机数生成器种子 = " + _one(_v))
    # Actor types to oversample：选择量，按文档取值分支
    _v = _get(values, "Actor types to oversample")
    if _v is None:
        parts.append("用于改进目标检测的 Actor 类型 Simulation 3D = Vehicles")
    elif _same(_v, "Vehicles"):
        parts.append("用于改进目标检测的 Actor 类型 Simulation 3D = Vehicles")
    elif _same(_v, "None"):
        parts.append("用于改进目标检测的 Actor 类型 Simulation 3D = None")
    elif _same(_v, "Simulation 3D Actors"):
        parts.append("用于改进目标检测的 Actor 类型 Simulation 3D = Simulation 3D Actors")
    elif _same(_v, "All Actors"):
        parts.append("用于改进目标检测的 Actor 类型 Simulation 3D = All Actors")
    else:
        parts.append("用于改进目标检测的 Actor 类型 Simulation 3D = " + _one(_v))

