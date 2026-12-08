# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/UAV Toolbox/Algorithms/Obstacle_Avoidance.md
"""块描述：uav.sluav.internal.system.ObstacleAvoidance（UAV Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "uav.sluav.internal.system.ObstacleAvoidance"
TITLE = "Obstacle Avoidance"
TOOLBOX = "UAV Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "UAV Toolbox/Algorithms/Obstacle_Avoidance.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用距离传感器数据和目标位置计算无障碍方向"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Obstacle Avoidance 模块使用距离传感器数据和目标位置计算无障碍方向。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Position", "input", "UAV 位置 vector"),
    ("Orientation", "input", "UAV 姿态 vector"),
    ("ObstaclePoints", "input", "障碍物位置 matrix"),
    ("TargetPostion", "input", "目标位置 vector"),
    ("DesiredDirection", "output", "期望方向 vector"),
    ("DesiredYaw", "output", "期望偏航角 scalar"),
    ("Status", "output", "无障碍方向状态 0 | 1 | 2 | 3"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sensor range limits (m)", "Sensor range limits (m)", "距离传感器限值", "value", "[0.2 10]"),
    ("Sensor horizontal field of view (deg)", "Sensor horizontal field of view (deg)", "距离传感器的水平视场限值", "value", "[-60 60]"),
    ("Sensor vertical field of view (deg)", "Sensor vertical field of view (deg)", "距离传感器的垂直视场限值", "value", "[-30 30]"),
    ("Sensor location [X, Y, Z] (m)", "Sensor location [X, Y, Z] (m)", "传感器在 UAV 上的安装位置", "value", "[0 0 0]"),
    ("Sensor orientation [Roll, Pitch, Yaw] (deg)", "Sensor orientation [Roll, Pitch, Yaw] (deg)", "安装在 UAV 上的传感器的方向", "value", "[0 0 0]"),
    ("Vehicle radius (m)", "Vehicle radius (m)", "UAV 半径", "value", "UAV 1"),
    ("Minimum distance to obstacle (m)", "Minimum distance to obstacle (m)", "UAV 与障碍物之间的安全距离", "value", "UAV to obstacle 1"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Histogram resolution (deg)", "Histogram resolution (deg)", "直方图网格分辨率", "value", "5"),
    ("Histogram window size", "Histogram window size", "直方图窗口大小", "value", "1"),
    ("Histogram threshold", "Histogram threshold", "计算直方图的阈值", "value", "1"),
    ("Maximum age of obstacle point", "Maximum age of obstacle point", "已记忆障碍点的最大保留时间", "value", "0"),
    ("Target direction weight", "Target direction weight", "目标方向的代价函数权重", "value", "5"),
    ("Current direction weight", "Current direction weight", "当前方向的代价函数权重", "value", "2"),
    ("Previous direction weight", "Previous direction weight", "先前方向的代价函数权重", "value", "2"),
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
    # Sensor range limits (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor range limits (m)")
    if _v in (None, ''):
        parts.append("距离传感器限值 = [0.2 10]")
    else:
        parts.append("距离传感器限值 = " + _one(_v))
    # Sensor horizontal field of view (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor horizontal field of view (deg)")
    if _v in (None, ''):
        parts.append("距离传感器的水平视场限值 = [-60 60]")
    else:
        parts.append("距离传感器的水平视场限值 = " + _one(_v))
    # Sensor vertical field of view (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor vertical field of view (deg)")
    if _v in (None, ''):
        parts.append("距离传感器的垂直视场限值 = [-30 30]")
    else:
        parts.append("距离传感器的垂直视场限值 = " + _one(_v))
    # Sensor location [X, Y, Z] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor location [X, Y, Z] (m)")
    if _v in (None, ''):
        parts.append("传感器在 UAV 上的安装位置 = [0 0 0]")
    else:
        parts.append("传感器在 UAV 上的安装位置 = " + _one(_v))
    # Sensor orientation [Roll, Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor orientation [Roll, Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("安装在 UAV 上的传感器的方向 = [0 0 0]")
    else:
        parts.append("安装在 UAV 上的传感器的方向 = " + _one(_v))
    # Vehicle radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle radius (m)")
    if _v in (None, ''):
        parts.append("UAV 半径 = 1")
    else:
        parts.append("UAV 半径 = " + _one(_v))
    # Minimum distance to obstacle (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum distance to obstacle (m)")
    if _v in (None, ''):
        parts.append("UAV 与障碍物之间的安全距离 = 1")
    else:
        parts.append("UAV 与障碍物之间的安全距离 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))
    # Histogram resolution (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Histogram resolution (deg)")
    if _v in (None, ''):
        parts.append("直方图网格分辨率 = 5")
    else:
        parts.append("直方图网格分辨率 = " + _one(_v))
    # Histogram window size：要填值或数据，取实例值或占位符
    _v = _get(values, "Histogram window size")
    if _v in (None, ''):
        parts.append("直方图窗口大小 = 1")
    else:
        parts.append("直方图窗口大小 = " + _one(_v))
    # Histogram threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Histogram threshold")
    if _v in (None, ''):
        parts.append("计算直方图的阈值 = 1")
    else:
        parts.append("计算直方图的阈值 = " + _one(_v))
    # Maximum age of obstacle point：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum age of obstacle point")
    if _v in (None, ''):
        parts.append("已记忆障碍点的最大保留时间 = 0")
    else:
        parts.append("已记忆障碍点的最大保留时间 = " + _one(_v))
    # Target direction weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Target direction weight")
    if _v in (None, ''):
        parts.append("目标方向的代价函数权重 = 5")
    else:
        parts.append("目标方向的代价函数权重 = " + _one(_v))
    # Current direction weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Current direction weight")
    if _v in (None, ''):
        parts.append("当前方向的代价函数权重 = 2")
    else:
        parts.append("当前方向的代价函数权重 = " + _one(_v))
    # Previous direction weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Previous direction weight")
    if _v in (None, ''):
        parts.append("先前方向的代价函数权重 = 2")
    else:
        parts.append("先前方向的代价函数权重 = " + _one(_v))

