# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Acceleration_and_Braking.md
"""块描述：Acceleration and Deceleration（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Acceleration and Deceleration"
TITLE = "Acceleration and Braking"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Acceleration_and_Braking.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成转向、加速和制动命令"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Acceleration and Braking 模块生成作为纵向位移或时间函数的直线参考轨迹。初始参考加速度和减速度可调。达到目标纵向速度后，该模块执行减速信号。该减速信号可在指定时间或指定纵向位移时执行。 故障跟踪附加选项允许您在制动前监测参数的一致性。默认设定值是标准 split-mu 测试（ISO 标准 141512）的上限。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("xdot", "input", "车辆纵向速度 scalar"),
    ("r", "input", "车辆横摆角速度 scalar"),
    ("SteerCmd", "input", "车辆方向盘转角 scalar"),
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
    ("Longitudinal acceleration at tStart, ax [g]", "Longitudinal acceleration at tStart, ax [g]", "仿真开始时的纵向加速度", "value", "0.5"),
    ("Longitudinal velocity setpoint, velRef", "Longitudinal velocity setpoint, velRef", "目标速度", "value", "50"),
    ("Longitudinal velocity setpoint units, velRefUnit []", "Longitudinal velocity setpoint units, velRefUnit []", "单位 mph", "value", None),
    ("Brake pedal actuation", "Brake pedal actuation", "制动踏板触发方式", "choice", "Time"),
    ("Brake actuation time, tBrake [s]", "Brake actuation time, tBrake [s]", "制动触发时间", "value", "15"),
    ("Longitudinal displacement of vehicle CG, xBrake [m]", "Longitudinal displacement of vehicle CG, xBrake [m]", "标称横向偏移", "value", "200"),
    ("Longitudinal deceleration at tBrake, axDecel [g]", "Longitudinal deceleration at tBrake, axDecel [g]", "减速度", "value", "1"),
    ("Set handwheel angle to 0 deg after braking", "Set handwheel angle to 0 deg after braking", "用于在制动后将方向盘转角设置为 0 度的选项", "toggle", "on"),
    ("Enable fault tracking before braking", "Enable fault tracking before braking", "用于启用制动前故障跟踪的选项", "toggle", "off"),
    ("Transport delay buffer size, bufferSize []", "Transport delay buffer size, bufferSize []", "传输延迟缓冲区大小", "value", "4096"),
    ("Longitudinal velocity and mean longitudinal velocity, velMaxDiff", "Longitudinal velocity and mean longitudinal velocity, velMaxDiff", "速度差", "value", "1"),
    ("Mean longitudinal velocity and longitudinal velocity reference, velMeanDiff", "Mean longitudinal velocity and longitudinal velocity reference, velMeanDiff", "速度容差", "value", "2"),
    ("Yaw velocity and mean yaw velocity, rMaxDiff [deg/s]", "Yaw velocity and mean yaw velocity, rMaxDiff [deg/s]", "速度容差", "value", "1"),
    ("Handwheel angle and mean handwheel angle, steerMaxDiff [deg]", "Handwheel angle and mean handwheel angle, steerMaxDiff [deg]", "方向盘转角容差", "value", "3"),
    ("Stop Simulation when fault occurs", "Stop Simulation when fault occurs", "用于在发生故障时停止仿真的选项", "toggle", "off"),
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
    # Longitudinal acceleration at tStart, ax [g]：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal acceleration at tStart, ax [g]")
    if _v in (None, ''):
        parts.append("仿真开始时的纵向加速度 = 0.5")
    else:
        parts.append("仿真开始时的纵向加速度 = " + _one(_v))
    # Longitudinal velocity setpoint, velRef：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity setpoint, velRef")
    if _v in (None, ''):
        parts.append("目标速度 = 50")
    else:
        parts.append("目标速度 = " + _one(_v))
    # Longitudinal velocity setpoint units, velRefUnit []：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity setpoint units, velRefUnit []")
    if _v not in (None, ''):
        parts.append("单位 mph = " + _one(_v))
    # Brake pedal actuation：选择量，按文档取值分支
    _v = _get(values, "Brake pedal actuation")
    if _v is None:
        parts.append("制动踏板触发方式 = Time")
    elif _same(_v, "Time"):
        parts.append("制动踏板触发方式 = Time")
    elif _same(_v, "Longitudinal displacement"):
        parts.append("制动踏板触发方式 = Longitudinal displacement")
    else:
        parts.append("制动踏板触发方式 = " + _one(_v))
    # Brake actuation time, tBrake [s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake actuation time, tBrake [s]")
    if _v in (None, ''):
        parts.append("制动触发时间 = 15")
    else:
        parts.append("制动触发时间 = " + _one(_v))
    # Longitudinal displacement of vehicle CG, xBrake [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal displacement of vehicle CG, xBrake [m]")
    if _v in (None, ''):
        parts.append("标称横向偏移 = 200")
    else:
        parts.append("标称横向偏移 = " + _one(_v))
    # Longitudinal deceleration at tBrake, axDecel [g]：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal deceleration at tBrake, axDecel [g]")
    if _v in (None, ''):
        parts.append("减速度 = 1")
    else:
        parts.append("减速度 = " + _one(_v))
    # Set handwheel angle to 0 deg after braking：开关量，if/else 分支
    _v = _get(values, "Set handwheel angle to 0 deg after braking")
    if _v is None:
        parts.append("用于在制动后将方向盘转角设置为 0 度的选项 = 开")
    elif _on(_v):
        parts.append("用于在制动后将方向盘转角设置为 0 度的选项 = 开")
    else:
        parts.append("用于在制动后将方向盘转角设置为 0 度的选项 = 关")
    # Enable fault tracking before braking：开关量，if/else 分支
    _v = _get(values, "Enable fault tracking before braking")
    if _v is None:
        parts.append("用于启用制动前故障跟踪的选项 = 关")
    elif _on(_v):
        parts.append("用于启用制动前故障跟踪的选项 = 开")
    else:
        parts.append("用于启用制动前故障跟踪的选项 = 关")
    # Transport delay buffer size, bufferSize []：要填值或数据，取实例值或占位符
    _v = _get(values, "Transport delay buffer size, bufferSize []")
    if _v in (None, ''):
        parts.append("传输延迟缓冲区大小 = 4096")
    else:
        parts.append("传输延迟缓冲区大小 = " + _one(_v))
    # Longitudinal velocity and mean longitudinal velocity, velMaxDiff：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity and mean longitudinal velocity, velMaxDiff")
    if _v in (None, ''):
        parts.append("速度差 = 1")
    else:
        parts.append("速度差 = " + _one(_v))
    # Mean longitudinal velocity and longitudinal velocity reference, velMeanDiff：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean longitudinal velocity and longitudinal velocity reference, velMeanDiff")
    if _v in (None, ''):
        parts.append("速度容差 = 2")
    else:
        parts.append("速度容差 = " + _one(_v))
    # Yaw velocity and mean yaw velocity, rMaxDiff [deg/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw velocity and mean yaw velocity, rMaxDiff [deg/s]")
    if _v in (None, ''):
        parts.append("速度容差 = 1")
    else:
        parts.append("速度容差 = " + _one(_v))
    # Handwheel angle and mean handwheel angle, steerMaxDiff [deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Handwheel angle and mean handwheel angle, steerMaxDiff [deg]")
    if _v in (None, ''):
        parts.append("方向盘转角容差 = 3")
    else:
        parts.append("方向盘转角容差 = " + _one(_v))
    # Stop Simulation when fault occurs：开关量，if/else 分支
    _v = _get(values, "Stop Simulation when fault occurs")
    if _v is None:
        parts.append("用于在发生故障时停止仿真的选项 = 关")
    elif _on(_v):
        parts.append("用于在发生故障时停止仿真的选项 = 开")
    else:
        parts.append("用于在发生故障时停止仿真的选项 = 关")

