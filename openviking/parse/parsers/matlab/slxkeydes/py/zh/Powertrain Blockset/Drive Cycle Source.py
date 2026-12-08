# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Vehicle Scenario Builder/Drive_Cycle_Source.md
"""块描述：Drive Cycle Source（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Drive Cycle Source"
TITLE = "Drive Cycle Source"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Vehicle Scenario Builder/Drive_Cycle_Source.md",
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Drive_Cycle_Source.md",
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Wide_Open_Throttle.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "标准或指定的纵向行驶循环"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Drive Cycle Source 模块生成标准或用户指定的纵向行驶工况。该模块的输出是车辆纵向参考速度随时间变化的函数，以及适用时的换挡计划。您可以使用该行驶工况来： 在给定换挡计划的情况下，预测车辆跟随指定速度曲线所需的发动机转矩和燃油消耗、为车辆控制和被控对象模型的闭环加速与制动指令生成真实的速度和换挡计划、研究、调节和优化覆盖多个行驶工况时的车辆控制、系统性能以及系统鲁棒性、识别超出标准化测试所规定容差的故障。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VelFdbk", "input", "车辆纵向速度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("RefSpd", "output", "车辆参考速度 scalar"),
    ("RefAcc", "output", "车辆参考加速度 scalar"),
    ("Gear", "output", "车辆挡位 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Drive cycle source", "Drive cycle source", "选择行驶循环源", "value", "FTP75"),
    ("From workspace", "From workspace", "工作区 variable", "value", None),
    ("Drive cycle source file", "Drive cycle source file", "文件名 .mat,.xls,.xlsx or.txt", "value", None),
    ("Repeat cyclically", "Repeat cyclically", "重复行驶循环", "toggle", "off"),
    ("Output acceleration", "Output acceleration", "输出加速度 off", "value", None),
    ("Output gear shift data", "Output gear shift data", "输出挡位", "toggle", "off"),
    ("Start time, t_wot1", "Start time, t_wot1", "行驶循环开始时间", "value", "5"),
    ("Initial reference speed, xdot_woto", "Initial reference speed, xdot_woto", "速度", "value", "0"),
    ("Nominal reference speed, xdot_wot1", "Nominal reference speed, xdot_wot1", "速度", "value", "30"),
    ("Time to start deceleration, t_wot2", "Time to start deceleration, t_wot2", "时间", "value", "20"),
    ("Final reference speed, xdot_wot2", "Final reference speed, xdot_wot2", "速度", "value", "0"),
    ("WOT simulation time, t_wotend", "WOT simulation time, t_wotend", "仿真持续时间", "value", "30"),
    ("Source velocity units", "Source velocity units", "指定速度单位 m/s", "value", None),
    ("Output velocity units", "Output velocity units", "指定速度单位 m/s", "value", None),
    ("Output acceleration units", "Output acceleration units", "指定加速度单位 m/s^2", "value", None),
    ("Output sample period (0 for continuous), dt", "Output sample period (0 for continuous), dt", "采样之间的周期", "value", "0"),
    ("Enable fault tracking", "Enable fault tracking", "启用故障跟踪", "toggle", "off"),
    ("Speed tolerance, velBnd", "Speed tolerance, velBnd", "行驶循环速度容差", "value", "2.0"),
    ("Speed tolerance units, velBndUnit", "Speed tolerance units, velBndUnit", "设置单位 mph", "value", None),
    ("Velocity feedback units, inUnit", "Velocity feedback units, inUnit", "设置速度反馈单位 m/s", "value", None),
    ("Time tolerance, timeBnd", "Time tolerance, timeBnd", "时间容差", "value", "1.0"),
    ("Enable Failure Tracking", "Enable Failure Tracking", "启用失效跟踪", "toggle", "off"),
    ("Stop simulation when trace fails", "Stop simulation when trace fails", "轨迹失败时停止仿真", "toggle", "off"),
    ("Maximum number of faults, maxFaultCnt", "Maximum number of faults, maxFaultCnt", "允许的最大故障数", "value", "10"),
    ("Maximum single fault time, maxFaultTime", "Maximum single fault time, maxFaultTime", "允许的单个故障最大持续时间", "value", "2.0"),
    ("Maximum total fault time, maxTotFaultTime", "Maximum total fault time, maxTotFaultTime", "最大总故障时间", "value", "15.0"),
    ("Display simulation trace", "Display simulation trace", "显示速度轨迹", "toggle", "off"),
    ("Simulation trace update rate, dtTrace", "Simulation trace update rate, dtTrace", "轨迹更新周期", "value", "1"),
    ("Simulation trace display window, traceWindow", "Simulation trace display window, traceWindow", "轨迹窗口更新速率", "value", "10"),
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
    # Drive cycle source：要填值或数据，取实例值或占位符
    _v = _get(values, "Drive cycle source")
    if _v in (None, ''):
        parts.append("选择行驶循环源 = FTP75")
    else:
        parts.append("选择行驶循环源 = " + _one(_v))
    # From workspace：要填值或数据，取实例值或占位符
    _v = _get(values, "From workspace")
    if _v not in (None, ''):
        parts.append("工作区 variable = " + _one(_v))
    # Drive cycle source file：要填值或数据，取实例值或占位符
    _v = _get(values, "Drive cycle source file")
    if _v not in (None, ''):
        parts.append("文件名 .mat,.xls,.xlsx or.txt = " + _one(_v))
    # Repeat cyclically：开关量，if/else 分支
    _v = _get(values, "Repeat cyclically")
    if _v is None:
        parts.append("重复行驶循环 = 关")
    elif _on(_v):
        parts.append("重复行驶循环 = 开")
    else:
        parts.append("重复行驶循环 = 关")
    # Output acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Output acceleration")
    if _v not in (None, ''):
        parts.append("输出加速度 off = " + _one(_v))
    # Output gear shift data：开关量，if/else 分支
    _v = _get(values, "Output gear shift data")
    if _v is None:
        parts.append("输出挡位 = 关")
    elif _on(_v):
        parts.append("输出挡位 = 开")
    else:
        parts.append("输出挡位 = 关")
    # Start time, t_wot1：要填值或数据，取实例值或占位符
    _v = _get(values, "Start time, t_wot1")
    if _v in (None, ''):
        parts.append("行驶循环开始时间 = 5")
    else:
        parts.append("行驶循环开始时间 = " + _one(_v))
    # Initial reference speed, xdot_woto：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial reference speed, xdot_woto")
    if _v in (None, ''):
        parts.append("速度 = 0")
    else:
        parts.append("速度 = " + _one(_v))
    # Nominal reference speed, xdot_wot1：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal reference speed, xdot_wot1")
    if _v in (None, ''):
        parts.append("速度 = 30")
    else:
        parts.append("速度 = " + _one(_v))
    # Time to start deceleration, t_wot2：要填值或数据，取实例值或占位符
    _v = _get(values, "Time to start deceleration, t_wot2")
    if _v in (None, ''):
        parts.append("时间 = 20")
    else:
        parts.append("时间 = " + _one(_v))
    # Final reference speed, xdot_wot2：要填值或数据，取实例值或占位符
    _v = _get(values, "Final reference speed, xdot_wot2")
    if _v in (None, ''):
        parts.append("速度 = 0")
    else:
        parts.append("速度 = " + _one(_v))
    # WOT simulation time, t_wotend：要填值或数据，取实例值或占位符
    _v = _get(values, "WOT simulation time, t_wotend")
    if _v in (None, ''):
        parts.append("仿真持续时间 = 30")
    else:
        parts.append("仿真持续时间 = " + _one(_v))
    # Source velocity units：要填值或数据，取实例值或占位符
    _v = _get(values, "Source velocity units")
    if _v not in (None, ''):
        parts.append("指定速度单位 m/s = " + _one(_v))
    # Output velocity units：要填值或数据，取实例值或占位符
    _v = _get(values, "Output velocity units")
    if _v not in (None, ''):
        parts.append("指定速度单位 m/s = " + _one(_v))
    # Output acceleration units：要填值或数据，取实例值或占位符
    _v = _get(values, "Output acceleration units")
    if _v not in (None, ''):
        parts.append("指定加速度单位 m/s^2 = " + _one(_v))
    # Output sample period (0 for continuous), dt：要填值或数据，取实例值或占位符
    _v = _get(values, "Output sample period (0 for continuous), dt")
    if _v in (None, ''):
        parts.append("采样之间的周期 = 0")
    else:
        parts.append("采样之间的周期 = " + _one(_v))
    # Enable fault tracking：开关量，if/else 分支
    _v = _get(values, "Enable fault tracking")
    if _v is None:
        parts.append("启用故障跟踪 = 关")
    elif _on(_v):
        parts.append("启用故障跟踪 = 开")
    else:
        parts.append("启用故障跟踪 = 关")
    # Speed tolerance, velBnd：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed tolerance, velBnd")
    if _v in (None, ''):
        parts.append("行驶循环速度容差 = 2.0")
    else:
        parts.append("行驶循环速度容差 = " + _one(_v))
    # Speed tolerance units, velBndUnit：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed tolerance units, velBndUnit")
    if _v not in (None, ''):
        parts.append("设置单位 mph = " + _one(_v))
    # Velocity feedback units, inUnit：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity feedback units, inUnit")
    if _v not in (None, ''):
        parts.append("设置速度反馈单位 m/s = " + _one(_v))
    # Time tolerance, timeBnd：要填值或数据，取实例值或占位符
    _v = _get(values, "Time tolerance, timeBnd")
    if _v in (None, ''):
        parts.append("时间容差 = 1.0")
    else:
        parts.append("时间容差 = " + _one(_v))
    # Enable Failure Tracking：开关量，if/else 分支
    _v = _get(values, "Enable Failure Tracking")
    if _v is None:
        parts.append("启用失效跟踪 = 关")
    elif _on(_v):
        parts.append("启用失效跟踪 = 开")
    else:
        parts.append("启用失效跟踪 = 关")
    # Stop simulation when trace fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when trace fails")
    if _v is None:
        parts.append("轨迹失败时停止仿真 = 关")
    elif _on(_v):
        parts.append("轨迹失败时停止仿真 = 开")
    else:
        parts.append("轨迹失败时停止仿真 = 关")
    # Maximum number of faults, maxFaultCnt：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of faults, maxFaultCnt")
    if _v in (None, ''):
        parts.append("允许的最大故障数 = 10")
    else:
        parts.append("允许的最大故障数 = " + _one(_v))
    # Maximum single fault time, maxFaultTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum single fault time, maxFaultTime")
    if _v in (None, ''):
        parts.append("允许的单个故障最大持续时间 = 2.0")
    else:
        parts.append("允许的单个故障最大持续时间 = " + _one(_v))
    # Maximum total fault time, maxTotFaultTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum total fault time, maxTotFaultTime")
    if _v in (None, ''):
        parts.append("最大总故障时间 = 15.0")
    else:
        parts.append("最大总故障时间 = " + _one(_v))
    # Display simulation trace：开关量，if/else 分支
    _v = _get(values, "Display simulation trace")
    if _v is None:
        parts.append("显示速度轨迹 = 关")
    elif _on(_v):
        parts.append("显示速度轨迹 = 开")
    else:
        parts.append("显示速度轨迹 = 关")
    # Simulation trace update rate, dtTrace：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation trace update rate, dtTrace")
    if _v in (None, ''):
        parts.append("轨迹更新周期 = 1")
    else:
        parts.append("轨迹更新周期 = " + _one(_v))
    # Simulation trace display window, traceWindow：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation trace display window, traceWindow")
    if _v in (None, ''):
        parts.append("轨迹窗口更新速率 = 10")
    else:
        parts.append("轨迹窗口更新速率 = " + _one(_v))

