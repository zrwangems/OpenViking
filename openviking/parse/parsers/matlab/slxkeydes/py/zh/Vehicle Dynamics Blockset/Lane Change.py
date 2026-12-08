# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Lane_Change.md
"""块描述：Lane Change（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Lane Change"
TITLE = "Lane Change"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Lane_Change.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成用于执行换道机动的命令"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Lane Change 模块生成执行换道机动的指令，并在车辆达到目标纵向速度后，根据所选机动调整加速度指令。随后，该模块根据纵向位移生成横向参考轨迹。该模块还会根据指定的赛道宽度生成指示左右车道边界的信号。 使用 Lane change type, changeType 参数选择所需的换道类型。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("xdot", "input", "车辆纵向速度 scalar"),
    ("X", "input", "车辆质心纵向位置 scalar"),
    ("Y", "input", "车辆质心横向位置 scalar"),
    ("psi", "input", "车辆横摆角 scalar"),
    ("DrvRef", "output", "驾驶员参考数据 bus"),
    ("DrvCmd", "output", "驾驶员命令数据 bus"),
    ("Info", "output", "信息数据 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Lane change type, changeType", "Lane change type, changeType", "要执行的换道类型 Double lane change", "choice", "(ISO 3888-1)"),
    ("Maneuver start time, tStart [s]", "Maneuver start time, tStart [s]", "开始时间", "value", "3"),
    ("Inertial longitudinal position of gate extrance, XGate [m]", "Inertial longitudinal position of gate extrance, XGate [m]", "门入口起点的全局纵向位置", "value", "176"),
    ("Longitudinal entrance velocity setpoint, velRef", "Longitudinal entrance velocity setpoint, velRef", "目标速度", "value", "35"),
    ("Longitudinal entrance velocity setpoint units, velRefUnit []", "Longitudinal entrance velocity setpoint units, velRefUnit []", "单位 mph", "value", None),
    ("Distance after target speed to begin reference, xStart [m]", "Distance after target speed to begin reference, xStart [m]", "纵向偏移", "value", "2"),
    ("Vehicle width, vehWidth [m]", "Vehicle width, vehWidth [m]", "标称车辆宽度", "value", "2"),
    ("Lateral offset, nomLatOffset [m]", "Lateral offset, nomLatOffset [m]", "标称横向偏移", "value", "0"),
    ("Lateral reference position breakpoints, latRefbp [m]", "Lateral reference position breakpoints, latRefbp [m]", "纵向路径断点 1-by- n vector", "value", None),
    ("Lateral reference data, latRef [m]", "Lateral reference data, latRef [m]", "横向路径参考点 1-by-7 vector", "value", None),
    ("Use reference data", "Use reference data", "使用参考数据的选项", "toggle", "on"),
    ("Stop simulation on course exit", "Stop simulation on course exit", "退出赛道时停止仿真的选项", "toggle", "off"),
    ("Output info bus", "Output info bus", "输出信息总线的选项", "toggle", "off"),
    ("Instantiate 3D cones (Simulation 3D Scene Configuration required)", "Instantiate 3D cones (Simulation 3D Scene Configuration required)", "用于实例化 3D 锥桶的选项", "toggle", "off"),
    ("Show Maneuver Plot", "Show Maneuver Plot", "可视化机动的选项 button", "action", None),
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
    # Lane change type, changeType：选择量，按文档取值分支
    _v = _get(values, "Lane change type, changeType")
    if _v is None:
        parts.append("要执行的换道类型 Double lane change = (ISO 3888-1)")
    elif _same(_v, "(ISO 3888-1)"):
        parts.append("要执行的换道类型 Double lane change = (ISO 3888-1)")
    elif _same(_v, "Obstacle avoidance (ISO 3888-2)"):
        parts.append("要执行的换道类型 Double lane change = Obstacle avoidance (ISO 3888-2)")
    elif _same(_v, "Obstacle avoidance truck-trailer (SAE J2179)"):
        parts.append("要执行的换道类型 Double lane change = Obstacle avoidance truck-trailer (SAE J2179)")
    else:
        parts.append("要执行的换道类型 Double lane change = " + _one(_v))
    # Maneuver start time, tStart [s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maneuver start time, tStart [s]")
    if _v in (None, ''):
        parts.append("开始时间 = 3")
    else:
        parts.append("开始时间 = " + _one(_v))
    # Inertial longitudinal position of gate extrance, XGate [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertial longitudinal position of gate extrance, XGate [m]")
    if _v in (None, ''):
        parts.append("门入口起点的全局纵向位置 = 176")
    else:
        parts.append("门入口起点的全局纵向位置 = " + _one(_v))
    # Longitudinal entrance velocity setpoint, velRef：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal entrance velocity setpoint, velRef")
    if _v in (None, ''):
        parts.append("目标速度 = 35")
    else:
        parts.append("目标速度 = " + _one(_v))
    # Longitudinal entrance velocity setpoint units, velRefUnit []：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal entrance velocity setpoint units, velRefUnit []")
    if _v not in (None, ''):
        parts.append("单位 mph = " + _one(_v))
    # Distance after target speed to begin reference, xStart [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance after target speed to begin reference, xStart [m]")
    if _v in (None, ''):
        parts.append("纵向偏移 = 2")
    else:
        parts.append("纵向偏移 = " + _one(_v))
    # Vehicle width, vehWidth [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle width, vehWidth [m]")
    if _v in (None, ''):
        parts.append("标称车辆宽度 = 2")
    else:
        parts.append("标称车辆宽度 = " + _one(_v))
    # Lateral offset, nomLatOffset [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral offset, nomLatOffset [m]")
    if _v in (None, ''):
        parts.append("标称横向偏移 = 0")
    else:
        parts.append("标称横向偏移 = " + _one(_v))
    # Lateral reference position breakpoints, latRefbp [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral reference position breakpoints, latRefbp [m]")
    if _v not in (None, ''):
        parts.append("纵向路径断点 1-by- n vector = " + _one(_v))
    # Lateral reference data, latRef [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral reference data, latRef [m]")
    if _v not in (None, ''):
        parts.append("横向路径参考点 1-by-7 vector = " + _one(_v))
    # Use reference data：开关量，if/else 分支
    _v = _get(values, "Use reference data")
    if _v is None:
        parts.append("使用参考数据的选项 = 开")
    elif _on(_v):
        parts.append("使用参考数据的选项 = 开")
    else:
        parts.append("使用参考数据的选项 = 关")
    # Stop simulation on course exit：开关量，if/else 分支
    _v = _get(values, "Stop simulation on course exit")
    if _v is None:
        parts.append("退出赛道时停止仿真的选项 = 关")
    elif _on(_v):
        parts.append("退出赛道时停止仿真的选项 = 开")
    else:
        parts.append("退出赛道时停止仿真的选项 = 关")
    # Output info bus：开关量，if/else 分支
    _v = _get(values, "Output info bus")
    if _v is None:
        parts.append("输出信息总线的选项 = 关")
    elif _on(_v):
        parts.append("输出信息总线的选项 = 开")
    else:
        parts.append("输出信息总线的选项 = 关")
    # Instantiate 3D cones (Simulation 3D Scene Configuration required)：开关量，if/else 分支
    _v = _get(values, "Instantiate 3D cones (Simulation 3D Scene Configuration required)")
    if _v is None:
        parts.append("用于实例化 3D 锥桶的选项 = 关")
    elif _on(_v):
        parts.append("用于实例化 3D 锥桶的选项 = 开")
    else:
        parts.append("用于实例化 3D 锥桶的选项 = 关")
    # Show Maneuver Plot：按钮型，只有帮助说明
    parts.append("可视化机动的选项")

