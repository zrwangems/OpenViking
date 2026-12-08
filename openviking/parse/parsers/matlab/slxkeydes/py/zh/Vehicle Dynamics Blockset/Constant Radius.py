# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Constant_Radius.md
"""块描述：Constant Radius（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Constant Radius"
TITLE = "Constant Radius"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Constant_Radius.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成用于跟踪恒定半径路径的命令"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Constant Radius 模块使用车辆反馈生成开环纵向速度参考值和参考位姿，以跟踪恒定半径路径；这有助于表征车辆的侧倾和不足转向响应，通常是在不同速度下。在将 Lateral control type, controlTypeLat 参数设置为 Stanley 后，您可以将这些参考值直接与 Predictive Driver 模块配合使用。您还可以改变半径和行驶方向，并可选地在指定的横向加速度限值处停止仿真。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "车辆质心纵向位置 scalar"),
    ("Y", "input", "车辆质心横向位置 scalar"),
    ("psi", "input", "车辆横摆角 scalar"),
    ("ay", "input", "车辆横向加速度 scalar"),
    ("DrvRef", "output", "驾驶员参考数据 bus"),
    ("DrvCmd", "output", "驾驶员命令数据 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maneuver start time, tStart [s]", "Maneuver start time, tStart [s]", "开始时间", "value", "2"),
    ("Longitudinal velocity setpoint, velRef", "Longitudinal velocity setpoint, velRef", "目标速度", "value", "35"),
    ("Longitudinal velocity setpoint units, velRefUnit []", "Longitudinal velocity setpoint units, velRefUnit []", "单位 mph", "value", None),
    ("R", "R", "要跟踪的半径", "value", "100"),
    ("Initial longitudinal position, X_o [m]", "Initial longitudinal position, X_o [m]", "初始纵向起点", "value", "0"),
    ("Initial lateral position, Y_o [m]", "Initial lateral position, Y_o [m]", "初始横向起点", "value", "0"),
    ("Initial yaw angle, psi_o [rad]", "Initial yaw angle, psi_o [rad]", "起始航向角", "value", "0"),
    ("Distance between inside and outside cone boundaries, radialConeDist [m]", "Distance between inside and outside cone boundaries, radialConeDist [m]", "锥桶之间的径向距离", "value", "6"),
    ("Lateral acceleration absolute threshold, ayMax [g]", "Lateral acceleration absolute threshold, ayMax [g]", "仿真停止前允许的最大横向加速度", "value", "0.5"),
    ("Maneuver direction, steerDir", "Maneuver direction, steerDir", "机动方向", "choice", "Right"),
    ("Stop simulation at lateral acceleration threshold", "Stop simulation at lateral acceleration threshold", "用于在横向加速度阈值处停止仿真的选项", "toggle", "off"),
    ("Instantiate 3D cones (Simulation 3D Scene Configuration required)", "Instantiate 3D cones (Simulation 3D Scene Configuration required)", "用于实例化 3D 锥桶的选项", "toggle", "off"),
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
    # Maneuver start time, tStart [s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maneuver start time, tStart [s]")
    if _v in (None, ''):
        parts.append("开始时间 = 2")
    else:
        parts.append("开始时间 = " + _one(_v))
    # Longitudinal velocity setpoint, velRef：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity setpoint, velRef")
    if _v in (None, ''):
        parts.append("目标速度 = 35")
    else:
        parts.append("目标速度 = " + _one(_v))
    # Longitudinal velocity setpoint units, velRefUnit []：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity setpoint units, velRefUnit []")
    if _v not in (None, ''):
        parts.append("单位 mph = " + _one(_v))
    # R：要填值或数据，取实例值或占位符
    _v = _get(values, "R")
    if _v in (None, ''):
        parts.append("要跟踪的半径 = 100")
    else:
        parts.append("要跟踪的半径 = " + _one(_v))
    # Initial longitudinal position, X_o [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial longitudinal position, X_o [m]")
    if _v in (None, ''):
        parts.append("初始纵向起点 = 0")
    else:
        parts.append("初始纵向起点 = " + _one(_v))
    # Initial lateral position, Y_o [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial lateral position, Y_o [m]")
    if _v in (None, ''):
        parts.append("初始横向起点 = 0")
    else:
        parts.append("初始横向起点 = " + _one(_v))
    # Initial yaw angle, psi_o [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial yaw angle, psi_o [rad]")
    if _v in (None, ''):
        parts.append("起始航向角 = 0")
    else:
        parts.append("起始航向角 = " + _one(_v))
    # Distance between inside and outside cone boundaries, radialConeDist [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance between inside and outside cone boundaries, radialConeDist [m]")
    if _v in (None, ''):
        parts.append("锥桶之间的径向距离 = 6")
    else:
        parts.append("锥桶之间的径向距离 = " + _one(_v))
    # Lateral acceleration absolute threshold, ayMax [g]：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral acceleration absolute threshold, ayMax [g]")
    if _v in (None, ''):
        parts.append("仿真停止前允许的最大横向加速度 = 0.5")
    else:
        parts.append("仿真停止前允许的最大横向加速度 = " + _one(_v))
    # Maneuver direction, steerDir：选择量，按文档取值分支
    _v = _get(values, "Maneuver direction, steerDir")
    if _v is None:
        parts.append("机动方向 = Right")
    elif _same(_v, "Right"):
        parts.append("机动方向 = Right")
    elif _same(_v, "Left"):
        parts.append("机动方向 = Left")
    else:
        parts.append("机动方向 = " + _one(_v))
    # Stop simulation at lateral acceleration threshold：开关量，if/else 分支
    _v = _get(values, "Stop simulation at lateral acceleration threshold")
    if _v is None:
        parts.append("用于在横向加速度阈值处停止仿真的选项 = 关")
    elif _on(_v):
        parts.append("用于在横向加速度阈值处停止仿真的选项 = 开")
    else:
        parts.append("用于在横向加速度阈值处停止仿真的选项 = 关")
    # Instantiate 3D cones (Simulation 3D Scene Configuration required)：开关量，if/else 分支
    _v = _get(values, "Instantiate 3D cones (Simulation 3D Scene Configuration required)")
    if _v is None:
        parts.append("用于实例化 3D 锥桶的选项 = 关")
    elif _on(_v):
        parts.append("用于实例化 3D 锥桶的选项 = 开")
    else:
        parts.append("用于实例化 3D 锥桶的选项 = 关")

