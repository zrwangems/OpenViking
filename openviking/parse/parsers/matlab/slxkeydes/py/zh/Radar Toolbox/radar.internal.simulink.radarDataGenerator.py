# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Radar Toolbox/Radar_Data_Generator.md
"""块描述：radar.internal.simulink.radarDataGenerator（Radar Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "radar.internal.simulink.radarDataGenerator"
TITLE = "Radar Data Generator"
TOOLBOX = "Radar Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Radar Toolbox/Radar_Data_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成雷达传感器检测和航迹"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Radar Data Generator 模块从场景读取器读取目标位姿和时间，并根据雷达传感器模型生成目标的检测报告和航迹报告。使用此模块可从包含目标、传感器和轨迹的场景生成传感器数据，您可以从 Scenario Reader (Automated Driving Toolbox) 模块或 Tracking Scenario Reader (Sensor Fusion and Tracking Toolbox) 读取该场景。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Targets (Body Frame)", "input", "目标位姿 Simulink ® bus containing MATLAB ® structure"),
    ("INS", "input", "来自 INS 的雷达位姿 Simulink bus containing MATLAB structure"),
    ("Time", "input", "当前仿真时间 nonnegative scalar"),
    ("Clustered detections", "output", "聚类目标检测 Simulink bus containing MATLAB structure"),
    ("Tracks", "output", "目标航迹 Simulink bus containing MATLAB structure"),
    ("Detections", "output", "未聚类目标检测 Simulink bus containing MATLAB structure"),
    ("Configuration", "output", "当前传感器配置 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Unique identifier of sensor", "Unique identifier of sensor", "唯一传感器标识符", "value", "0"),
    ("Update rate (Hz)", "Update rate (Hz)", "传感器更新率", "value", "10"),
    ("Translation [ X, Y, Z ] relative to ego origin (m)", "Translation [ X, Y, Z ] relative to ego origin (m)", "雷达在平台上的安装位置", "value", "[3.4,0,0.2]"),
    ("Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)", "Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)", "雷达安装旋转角度", "value", "[0 0 0]"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "启用雷达测量目标仰角", "toggle", "off"),
    ("Enable range rate measurements", "Enable range rate measurements", "启用雷达测量目标距离变化率", "toggle", "on"),
    ("Add noise to measurements", "Add noise to measurements", "启用向雷达传感器测量值添加噪声", "toggle", "on"),
    ("Enable false reports", "Enable false reports", "启用创建雷达虚警检测", "toggle", "on"),
    ("Enable occlusion", "Enable occlusion", "启用视线遮挡", "toggle", "on"),
    ("Enable ghosts", "Enable ghosts", "启用鬼影目标", "toggle", "off"),
    ("Maximum number of target reports", "Maximum number of target reports", "检测或航迹的最大数量", "value", "50"),
    ("Target reporting format", "Target reporting format", "生成的目标报告格式", "choice", "Clustered detections"),
    ("Coordinate system", "Coordinate system", "报告的检测的坐标系", "choice", "Body"),
    ("Source of target truth time", "Source of target truth time", "目标真值时间的来源", "choice", "Auto"),
    ("Enable INS", "Enable INS", "启用 INS 输入端口", "toggle", "off"),
    ("Source of output target report bus name", "Source of output target report bus name", "输出目标报告总线名称的来源", "choice", "Auto"),
    ("Specify an output target report bus name", "Specify an output target report bus name", "目标报告输出总线的名称", "choice", "BusRadarDataGenerator"),
    ("Enable radar configuration output", "Enable radar configuration output", "启用雷达配置输出", "toggle", "off"),
    ("Source of output config bus name", "Source of output config bus name", "输出配置总线名称的来源", "choice", "Auto"),
    ("Specify an output config bus name", "Specify an output config bus name", "目标报告输出总线的名称", "choice", "BusRadarDataGeneratorConfig"),
    ("Azimuth resolution (deg)", "Azimuth resolution (deg)", "雷达方位角分辨率", "value", "4"),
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
    ("Filter initialization function name", "Filter initialization function name", "卡尔曼滤波器初始化函数", "choice", "initcvekf"),
    ("M and N for the M-out-of-N confirmation", "M and N for the M-out-of-N confirmation", "航迹确认阈值", "value", "[2 3]"),
    ("P and R for the P-out-of-R deletion", "P and R for the P-out-of-R deletion", "航迹删除阈值", "value", "[5 5]"),
    ("Random number generation", "Random number generation", "指定随机数生成器种子的方法", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "随机数生成器种子", "value", "0"),
    ("Target profiles definition", "Target profiles definition", "指定目标配置文件的方法 From Scenario", "value", "Reader block"),
    ("MATLAB expression for target profiles", "MATLAB expression for target profiles", "用于目标配置文件的 MATLAB 表达式", "value", None),
    ("Unique target identifiers", "Unique target identifiers", "场景定义的目标标识符", "value", "[]"),
    ("Target classification identifiers", "Target classification identifiers", "用户定义的分类标识符", "value", "0"),
    ("Length of target cuboids (m)", "Length of target cuboids (m)", "目标长方体的长度", "value", "4.7"),
    ("Width of target cuboids (m)", "Width of target cuboids (m)", "目标长方体的宽度", "value", "1.8"),
    ("Height of heights cuboids (m)", "Height of heights cuboids (m)", "目标物长方体的高度", "value", "1.4"),
    ("Rotational center of target cuboids (m)", "Rotational center of target cuboids (m)", "目标长方体的旋转中心", "value", "（[-1.35, 0, 0]）"),
    ("Target signatures", "Target signatures", "目标特征 cell array", "value", None),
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
        parts.append("唯一传感器标识符 = 0")
    else:
        parts.append("唯一传感器标识符 = " + _one(_v))
    # Update rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Update rate (Hz)")
    if _v in (None, ''):
        parts.append("传感器更新率 = 10")
    else:
        parts.append("传感器更新率 = " + _one(_v))
    # Translation [ X, Y, Z ] relative to ego origin (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Translation [ X, Y, Z ] relative to ego origin (m)")
    if _v in (None, ''):
        parts.append("雷达在平台上的安装位置 = [3.4,0,0.2]")
    else:
        parts.append("雷达在平台上的安装位置 = " + _one(_v))
    # Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation [Yaw,Pitch,Roll] relative to ego's frame (deg)")
    if _v in (None, ''):
        parts.append("雷达安装旋转角度 = [0 0 0]")
    else:
        parts.append("雷达安装旋转角度 = " + _one(_v))
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("启用雷达测量目标仰角 = 关")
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
    # Add noise to measurements：开关量，if/else 分支
    _v = _get(values, "Add noise to measurements")
    if _v is None:
        parts.append("启用向雷达传感器测量值添加噪声 = 开")
    elif _on(_v):
        parts.append("启用向雷达传感器测量值添加噪声 = 开")
    else:
        parts.append("启用向雷达传感器测量值添加噪声 = 关")
    # Enable false reports：开关量，if/else 分支
    _v = _get(values, "Enable false reports")
    if _v is None:
        parts.append("启用创建雷达虚警检测 = 开")
    elif _on(_v):
        parts.append("启用创建雷达虚警检测 = 开")
    else:
        parts.append("启用创建雷达虚警检测 = 关")
    # Enable occlusion：开关量，if/else 分支
    _v = _get(values, "Enable occlusion")
    if _v is None:
        parts.append("启用视线遮挡 = 开")
    elif _on(_v):
        parts.append("启用视线遮挡 = 开")
    else:
        parts.append("启用视线遮挡 = 关")
    # Enable ghosts：开关量，if/else 分支
    _v = _get(values, "Enable ghosts")
    if _v is None:
        parts.append("启用鬼影目标 = 关")
    elif _on(_v):
        parts.append("启用鬼影目标 = 开")
    else:
        parts.append("启用鬼影目标 = 关")
    # Maximum number of target reports：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of target reports")
    if _v in (None, ''):
        parts.append("检测或航迹的最大数量 = 50")
    else:
        parts.append("检测或航迹的最大数量 = " + _one(_v))
    # Target reporting format：选择量，按文档取值分支
    _v = _get(values, "Target reporting format")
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
    # Coordinate system：选择量，按文档取值分支
    _v = _get(values, "Coordinate system")
    if _v is None:
        parts.append("报告的检测的坐标系 = Body")
    elif _same(_v, "Body"):
        parts.append("报告的检测的坐标系 = Body")
    elif _same(_v, "Sensor rectangular"):
        parts.append("报告的检测的坐标系 = Sensor rectangular")
    elif _same(_v, "Sensor spherical"):
        parts.append("报告的检测的坐标系 = Sensor spherical")
    elif _same(_v, "Scenario"):
        parts.append("报告的检测的坐标系 = Scenario")
    else:
        parts.append("报告的检测的坐标系 = " + _one(_v))
    # Source of target truth time：选择量，按文档取值分支
    _v = _get(values, "Source of target truth time")
    if _v is None:
        parts.append("目标真值时间的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("目标真值时间的来源 = Auto")
    elif _same(_v, "Input port"):
        parts.append("目标真值时间的来源 = Input port")
    else:
        parts.append("目标真值时间的来源 = " + _one(_v))
    # Enable INS：开关量，if/else 分支
    _v = _get(values, "Enable INS")
    if _v is None:
        parts.append("启用 INS 输入端口 = 关")
    elif _on(_v):
        parts.append("启用 INS 输入端口 = 开")
    else:
        parts.append("启用 INS 输入端口 = 关")
    # Source of output target report bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output target report bus name")
    if _v is None:
        parts.append("输出目标报告总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输出目标报告总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输出目标报告总线名称的来源 = Property")
    else:
        parts.append("输出目标报告总线名称的来源 = " + _one(_v))
    # Specify an output target report bus name：选择量，按文档取值分支
    _v = _get(values, "Specify an output target report bus name")
    if _v is None:
        parts.append("目标报告输出总线的名称 = BusRadarDataGenerator")
    elif _same(_v, "BusRadarDataGenerator"):
        parts.append("目标报告输出总线的名称 = BusRadarDataGenerator")
    elif _same(_v, "valid bus name"):
        parts.append("目标报告输出总线的名称 = valid bus name")
    else:
        parts.append("目标报告输出总线的名称 = " + _one(_v))
    # Enable radar configuration output：开关量，if/else 分支
    _v = _get(values, "Enable radar configuration output")
    if _v is None:
        parts.append("启用雷达配置输出 = 关")
    elif _on(_v):
        parts.append("启用雷达配置输出 = 开")
    else:
        parts.append("启用雷达配置输出 = 关")
    # Source of output config bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output config bus name")
    if _v is None:
        parts.append("输出配置总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输出配置总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输出配置总线名称的来源 = Property")
    else:
        parts.append("输出配置总线名称的来源 = " + _one(_v))
    # Specify an output config bus name：选择量，按文档取值分支
    _v = _get(values, "Specify an output config bus name")
    if _v is None:
        parts.append("目标报告输出总线的名称 = BusRadarDataGeneratorConfig")
    elif _same(_v, "BusRadarDataGeneratorConfig"):
        parts.append("目标报告输出总线的名称 = BusRadarDataGeneratorConfig")
    elif _same(_v, "valid bus name"):
        parts.append("目标报告输出总线的名称 = valid bus name")
    else:
        parts.append("目标报告输出总线的名称 = " + _one(_v))
    # Azimuth resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth resolution (deg)")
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
    # Filter initialization function name：选择量，按文档取值分支
    _v = _get(values, "Filter initialization function name")
    if _v is None:
        parts.append("卡尔曼滤波器初始化函数 = initcvekf")
    elif _same(_v, "initcvekf"):
        parts.append("卡尔曼滤波器初始化函数 = initcvekf")
    elif _same(_v, "function handle"):
        parts.append("卡尔曼滤波器初始化函数 = function handle")
    else:
        parts.append("卡尔曼滤波器初始化函数 = " + _one(_v))
    # M and N for the M-out-of-N confirmation：要填值或数据，取实例值或占位符
    _v = _get(values, "M and N for the M-out-of-N confirmation")
    if _v in (None, ''):
        parts.append("航迹确认阈值 = [2 3]")
    else:
        parts.append("航迹确认阈值 = " + _one(_v))
    # P and R for the P-out-of-R deletion：要填值或数据，取实例值或占位符
    _v = _get(values, "P and R for the P-out-of-R deletion")
    if _v in (None, ''):
        parts.append("航迹删除阈值 = [5 5]")
    else:
        parts.append("航迹删除阈值 = " + _one(_v))
    # Random number generation：选择量，按文档取值分支
    _v = _get(values, "Random number generation")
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
    # Target profiles definition：要填值或数据，取实例值或占位符
    _v = _get(values, "Target profiles definition")
    if _v in (None, ''):
        parts.append("指定目标配置文件的方法 From Scenario = Reader block")
    else:
        parts.append("指定目标配置文件的方法 From Scenario = " + _one(_v))
    # MATLAB expression for target profiles：要填值或数据，取实例值或占位符
    _v = _get(values, "MATLAB expression for target profiles")
    if _v not in (None, ''):
        parts.append("用于目标配置文件的 MATLAB 表达式 = " + _one(_v))
    # Unique target identifiers：要填值或数据，取实例值或占位符
    _v = _get(values, "Unique target identifiers")
    if _v in (None, ''):
        parts.append("场景定义的目标标识符 = []")
    else:
        parts.append("场景定义的目标标识符 = " + _one(_v))
    # Target classification identifiers：要填值或数据，取实例值或占位符
    _v = _get(values, "Target classification identifiers")
    if _v in (None, ''):
        parts.append("用户定义的分类标识符 = 0")
    else:
        parts.append("用户定义的分类标识符 = " + _one(_v))
    # Length of target cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Length of target cuboids (m)")
    if _v in (None, ''):
        parts.append("目标长方体的长度 = 4.7")
    else:
        parts.append("目标长方体的长度 = " + _one(_v))
    # Width of target cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Width of target cuboids (m)")
    if _v in (None, ''):
        parts.append("目标长方体的宽度 = 1.8")
    else:
        parts.append("目标长方体的宽度 = " + _one(_v))
    # Height of heights cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height of heights cuboids (m)")
    if _v in (None, ''):
        parts.append("目标物长方体的高度 = 1.4")
    else:
        parts.append("目标物长方体的高度 = " + _one(_v))
    # Rotational center of target cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational center of target cuboids (m)")
    if _v in (None, ''):
        parts.append("目标长方体的旋转中心 = （[-1.35, 0, 0]）")
    else:
        parts.append("目标长方体的旋转中心 = " + _one(_v))
    # Target signatures：要填值或数据，取实例值或占位符
    _v = _get(values, "Target signatures")
    if _v not in (None, ''):
        parts.append("目标特征 cell array = " + _one(_v))

