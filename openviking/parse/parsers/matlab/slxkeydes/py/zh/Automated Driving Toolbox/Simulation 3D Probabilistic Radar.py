# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Simulation 3D/Simulation_3D_Probabilistic_Radar.md
"""块描述：Simulation 3D Probabilistic Radar（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Probabilistic Radar"
TITLE = "Simulation 3D Probabilistic Radar"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Simulation 3D/Simulation_3D_Probabilistic_Radar.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "3D 仿真环境中的概率雷达传感器模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "注意 使用 Simulation 3D Probabilistic Radar 模块仿真模型需要 Simulink® 3D Animation™。 Simulation 3D Probabilistic Radar 模块提供与 3D 仿真环境中概率雷达传感器的接口。此环境使用 Epic Games® 的 Unreal Engine® 渲染。您可以指定雷达模型以及精度、偏置和检测参数。 该模块使用采样时间捕获雷达检测，并输出对象检测报告列表。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "output", "目标检测 Simulink bus containing MATLAB ® structure"),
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
    ("Mounting location", "Mounting location", "传感器安装位置", "value", "Origin"),
    ("Specify offset", "Specify offset", "指定相对于安装位置的偏移", "toggle", "off"),
    ("Relative translation [X, Y, Z] (m)", "Relative translation [X, Y, Z] (m)", "相对于安装位置的平移偏移量", "value", "[0, 0, 0]"),
    ("Relative rotation [Roll, Pitch, Yaw] (deg)", "Relative rotation [Roll, Pitch, Yaw] (deg)", "相对于安装位置的旋转偏移量", "value", "[0, 0, 0]"),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
    ("Azimuthal resolution of radar (deg)", "Azimuthal resolution of radar (deg)", "雷达方位角分辨率", "value", "4"),
    ("Elevation resolution of radar (deg)", "Elevation resolution of radar (deg)", "雷达仰角分辨率", "value", "5"),
    ("Range resolution of radar (m)", "Range resolution of radar (m)", "雷达距离分辨率", "value", "2.5"),
    ("Range rate resolution of radar (m/s)", "Range rate resolution of radar (m/s)", "雷达的距离变化率分辨率", "value", "0.5"),
    ("Fractional azimuthal bias component", "Fractional azimuthal bias component", "方位角偏差比例", "value", "0.1"),
    ("Fractional elevation bias component", "Fractional elevation bias component", "仰角偏差比例", "value", "0.1"),
    ("Fractional range bias component", "Fractional range bias component", "距离偏差比例", "value", "0.05"),
    ("Fractional range rate bias component", "Fractional range rate bias component", "距离变化率偏差比例", "value", "0.05"),
    ("Field of view (deg)", "Field of view (deg)", "视场", "value", "[20, 5]"),
    ("Detection ranges (m)", "Detection ranges (m)", "检测距离", "value", "[1, 150]"),
    ("Range rates (m/s)", "Range rates (m/s)", "最小和最大检测距离变化率", "value", "[-100, 100]"),
    ("Detection probability", "Detection probability", "雷达检测到目标的概率", "value", "0.9"),
    ("False alarm rate", "False alarm rate", "虚警率", "value", "1e-6"),
    ("Detection probability range (m):", "Detection probability range (m):", "给定检测概率下的参考距离", "value", "100"),
    ("Reference radar cross section (dBsm)", "Reference radar cross section (dBsm)", "给定检测概率下的参考雷达截面积", "value", "0"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "启用雷达测量仰角", "toggle", "on"),
    ("Enable range rate measurements", "Enable range rate measurements", "启用雷达测量距离变化率", "toggle", "on"),
    ("Enable measurement noise", "Enable measurement noise", "启用向雷达传感器测量添加噪声", "toggle", "on"),
    ("Enable false detections", "Enable false detections", "启用报告雷达虚警检测", "toggle", "on"),
    ("Random number generator method", "Random number generator method", "设置随机数生成器种子的方法", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "随机数生成器种子", "value", "0"),
    ("Maximum reported", "Maximum reported", "报告的最大检测数", "value", "50"),
    ("Coordinate system", "Coordinate system", "报告的检测的坐标系 Ego", "choice", "Cartesian"),
    ("Specify output bus name", "Specify output bus name", "指定输出总线名称", "toggle", "off"),
    ("Output bus name", "Output bus name", "输出总线名称", "choice", "BusSimulation3DRadarTruthSensor"),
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
    # Mounting location：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location")
    if _v in (None, ''):
        parts.append("传感器安装位置 = Origin")
    else:
        parts.append("传感器安装位置 = " + _one(_v))
    # Specify offset：开关量，if/else 分支
    _v = _get(values, "Specify offset")
    if _v is None:
        parts.append("指定相对于安装位置的偏移 = 关")
    elif _on(_v):
        parts.append("指定相对于安装位置的偏移 = 开")
    else:
        parts.append("指定相对于安装位置的偏移 = 关")
    # Relative translation [X, Y, Z] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative translation [X, Y, Z] (m)")
    if _v in (None, ''):
        parts.append("相对于安装位置的平移偏移量 = [0, 0, 0]")
    else:
        parts.append("相对于安装位置的平移偏移量 = " + _one(_v))
    # Relative rotation [Roll, Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative rotation [Roll, Pitch, Yaw] (deg)")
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
    # Azimuthal resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("雷达方位角分辨率 = 4")
    else:
        parts.append("雷达方位角分辨率 = " + _one(_v))
    # Elevation resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("雷达仰角分辨率 = 5")
    else:
        parts.append("雷达仰角分辨率 = " + _one(_v))
    # Range resolution of radar (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range resolution of radar (m)")
    if _v in (None, ''):
        parts.append("雷达距离分辨率 = 2.5")
    else:
        parts.append("雷达距离分辨率 = " + _one(_v))
    # Range rate resolution of radar (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate resolution of radar (m/s)")
    if _v in (None, ''):
        parts.append("雷达的距离变化率分辨率 = 0.5")
    else:
        parts.append("雷达的距离变化率分辨率 = " + _one(_v))
    # Fractional azimuthal bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional azimuthal bias component")
    if _v in (None, ''):
        parts.append("方位角偏差比例 = 0.1")
    else:
        parts.append("方位角偏差比例 = " + _one(_v))
    # Fractional elevation bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional elevation bias component")
    if _v in (None, ''):
        parts.append("仰角偏差比例 = 0.1")
    else:
        parts.append("仰角偏差比例 = " + _one(_v))
    # Fractional range bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range bias component")
    if _v in (None, ''):
        parts.append("距离偏差比例 = 0.05")
    else:
        parts.append("距离偏差比例 = " + _one(_v))
    # Fractional range rate bias component：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range rate bias component")
    if _v in (None, ''):
        parts.append("距离变化率偏差比例 = 0.05")
    else:
        parts.append("距离变化率偏差比例 = " + _one(_v))
    # Field of view (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field of view (deg)")
    if _v in (None, ''):
        parts.append("视场 = [20, 5]")
    else:
        parts.append("视场 = " + _one(_v))
    # Detection ranges (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection ranges (m)")
    if _v in (None, ''):
        parts.append("检测距离 = [1, 150]")
    else:
        parts.append("检测距离 = " + _one(_v))
    # Range rates (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rates (m/s)")
    if _v in (None, ''):
        parts.append("最小和最大检测距离变化率 = [-100, 100]")
    else:
        parts.append("最小和最大检测距离变化率 = " + _one(_v))
    # Detection probability：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability")
    if _v in (None, ''):
        parts.append("雷达检测到目标的概率 = 0.9")
    else:
        parts.append("雷达检测到目标的概率 = " + _one(_v))
    # False alarm rate：要填值或数据，取实例值或占位符
    _v = _get(values, "False alarm rate")
    if _v in (None, ''):
        parts.append("虚警率 = 1e-6")
    else:
        parts.append("虚警率 = " + _one(_v))
    # Detection probability range (m):：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability range (m):")
    if _v in (None, ''):
        parts.append("给定检测概率下的参考距离 = 100")
    else:
        parts.append("给定检测概率下的参考距离 = " + _one(_v))
    # Reference radar cross section (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference radar cross section (dBsm)")
    if _v in (None, ''):
        parts.append("给定检测概率下的参考雷达截面积 = 0")
    else:
        parts.append("给定检测概率下的参考雷达截面积 = " + _one(_v))
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("启用雷达测量仰角 = 开")
    elif _on(_v):
        parts.append("启用雷达测量仰角 = 开")
    else:
        parts.append("启用雷达测量仰角 = 关")
    # Enable range rate measurements：开关量，if/else 分支
    _v = _get(values, "Enable range rate measurements")
    if _v is None:
        parts.append("启用雷达测量距离变化率 = 开")
    elif _on(_v):
        parts.append("启用雷达测量距离变化率 = 开")
    else:
        parts.append("启用雷达测量距离变化率 = 关")
    # Enable measurement noise：开关量，if/else 分支
    _v = _get(values, "Enable measurement noise")
    if _v is None:
        parts.append("启用向雷达传感器测量添加噪声 = 开")
    elif _on(_v):
        parts.append("启用向雷达传感器测量添加噪声 = 开")
    else:
        parts.append("启用向雷达传感器测量添加噪声 = 关")
    # Enable false detections：开关量，if/else 分支
    _v = _get(values, "Enable false detections")
    if _v is None:
        parts.append("启用报告雷达虚警检测 = 开")
    elif _on(_v):
        parts.append("启用报告雷达虚警检测 = 开")
    else:
        parts.append("启用报告雷达虚警检测 = 关")
    # Random number generator method：选择量，按文档取值分支
    _v = _get(values, "Random number generator method")
    if _v is None:
        parts.append("设置随机数生成器种子的方法 = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("设置随机数生成器种子的方法 = Repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("设置随机数生成器种子的方法 = Specify seed")
    elif _same(_v, "Not repeatable"):
        parts.append("设置随机数生成器种子的方法 = Not repeatable")
    else:
        parts.append("设置随机数生成器种子的方法 = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("随机数生成器种子 = 0")
    else:
        parts.append("随机数生成器种子 = " + _one(_v))
    # Maximum reported：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum reported")
    if _v in (None, ''):
        parts.append("报告的最大检测数 = 50")
    else:
        parts.append("报告的最大检测数 = " + _one(_v))
    # Coordinate system：选择量，按文档取值分支
    _v = _get(values, "Coordinate system")
    if _v is None:
        parts.append("报告的检测的坐标系 Ego = Cartesian")
    elif _same(_v, "Cartesian"):
        parts.append("报告的检测的坐标系 Ego = Cartesian")
    elif _same(_v, "Sensor Cartesian"):
        parts.append("报告的检测的坐标系 Ego = Sensor Cartesian")
    elif _same(_v, "Sensor spherical"):
        parts.append("报告的检测的坐标系 Ego = Sensor spherical")
    else:
        parts.append("报告的检测的坐标系 Ego = " + _one(_v))
    # Specify output bus name：开关量，if/else 分支
    _v = _get(values, "Specify output bus name")
    if _v is None:
        parts.append("指定输出总线名称 = 关")
    elif _on(_v):
        parts.append("指定输出总线名称 = 开")
    else:
        parts.append("指定输出总线名称 = 关")
    # Output bus name：选择量，按文档取值分支
    _v = _get(values, "Output bus name")
    if _v is None:
        parts.append("输出总线名称 = BusSimulation3DRadarTruthSensor")
    elif _same(_v, "BusSimulation3DRadarTruthSensor"):
        parts.append("输出总线名称 = BusSimulation3DRadarTruthSensor")
    elif _same(_v, "valid bus name"):
        parts.append("输出总线名称 = valid bus name")
    else:
        parts.append("输出总线名称 = " + _one(_v))

